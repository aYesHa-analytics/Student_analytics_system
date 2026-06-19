import pandas as pd
import os
from datetime import datetime


# ------------------- LOAD DATA -------------------
def load_data(file_path='students.csv'):
    """Load student data from CSV file"""
    if not os.path.exists(file_path):
        print("No data file found. Creating a new one...")
        # Create empty dataframe with proper columns
        columns = ['StudentID', 'Name', 'Class', 'Math', 'Science', 'English', 'History']
        df = pd.DataFrame(columns=columns)
        df.to_csv(file_path, index=False)
        return df
    
    try:
        df = pd.read_csv(file_path)
        # Make sure marks are numbers
        subjects = ['Math', 'Science', 'English', 'History']
        for sub in subjects:
            df[sub] = pd.to_numeric(df[sub], errors='coerce')
        
        print(f" Loaded {len(df)} student records successfully!")
        return df
    except Exception as e:
        print(f"Error loading file: {e}")
        return pd.DataFrame()


def save_data(df, file_path='students.csv'):
    """Save data back to CSV file"""
    try:
        df.to_csv(file_path, index=False)
        print(f"Data saved successfully at {datetime.now().strftime('%H:%M:%S')}")
    except Exception as e:
        print(f"Error saving file: {e}")


def calculate_performance(row):
    """Calculate total, average, percentage and grade for one student"""
    math = row['Math']
    science = row['Science']
    english = row['English']
    history = row['History']
    
    total = math + science + english + history
    average = total / 4
    percentage = average
    
    # Simple grading system
    if percentage >= 90:
        grade = 'A'
    elif percentage >= 85:
        grade = 'B'
    elif percentage >= 78:
        grade = 'C'
    elif percentage >= 65:
        grade = 'D'
    else:
        grade = 'F'
    
    return total, round(average, 2), round(percentage, 2), grade

# ------------------- ADD NEW STUDENT -------------------
def add_student(df):
    """Add a new student record"""
    try:
        print("\n--- Add New Student ---")
        student_id = input("Enter Student ID (e.g. S009): ").strip().upper()
        
        if student_id in df['StudentID'].values:
            print(" This Student ID already exists!")
            return df
        
        name = input("Enter Student Name: ").strip()
        class_num = int(input("Enter Class (10-12): "))
        
        print("Enter marks (0-100):")
        math = float(input("Math: "))
        science = float(input("Science: "))
        english = float(input("English: "))
        history = float(input("History: "))
        
        # Create new row
        new_row = {
            'StudentID': student_id,
            'Name': name,
            'Class': class_num,
            'Math': math,
            'Science': science,
            'English': english,
            'History': history
        }
        
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        print(" Student added successfully!")
        return df
        
    except ValueError:
        print(" Invalid input! Please enter numbers where required.")
        return df
    except Exception as e:
        print(f"Error: {e}")
        return df

# ------------------- UPDATE STUDENT -------------------
def update_student(df):
    """Update existing student information"""
    student_id = input("\nEnter Student ID to update: ").strip().upper()
    
    if student_id not in df['StudentID'].values:
        print(" Student not found!")
        return df
    
    # Find the student
    idx = df[df['StudentID'] == student_id].index[0]
    print("\nCurrent Details:")
    print(df.loc[idx])
    
    print("\nEnter new values (press Enter to keep old value):")
    name = input("Name: ").strip()
    if name:
        df.at[idx, 'Name'] = name
    
    subjects = ['Math', 'Science', 'English', 'History']
    for sub in subjects:
        val = input(f"{sub} Marks: ").strip()
        if val:
            try:
                df.at[idx, sub] = float(val)
            except ValueError:
                print(f"Invalid {sub} marks!")
    
    print(" Student updated successfully!")
    return df

# ------------------- DELETE STUDENT -------------------
def delete_student(df):
    """Delete a student record"""
    student_id = input("\nEnter Student ID to delete: ").strip().upper()
    
    if student_id not in df['StudentID'].values:
        print(" Student not found!")
        return df
    
    confirm = input(f"Are you sure you want to delete {student_id}? (y/n): ").lower()
    if confirm == 'y':
        df = df[df['StudentID'] != student_id].reset_index(drop=True)
        print(" Student deleted successfully!")
    else:
        print("Deletion cancelled.")
    return df

# ------------------- VIEW ALL STUDENTS -------------------
def view_all_students(df):
    """Display all students"""
    print("\n" + "="*90)
    print("ALL STUDENT RECORDS")
    print("="*90)
    if df.empty:
        print("No students found!")
    else:
        print(df.to_string(index=False))
    print("="*90)

# ------------------- ANALYTICS DASHBOARD -------------------
def generate_analytics(df):
    """Show complete performance analytics"""
    print("\n" + "="*70)
    print(" STUDENT PERFORMANCE ANALYTICS DASHBOARD")
    print("="*70)
    
    if df.empty:
        print("No data available!")
        return df
    
    # Calculate performance for all students
    df_temp = df.copy()
    performance = df_temp.apply(lambda row: calculate_performance(row), axis=1, result_type='expand')
    df_temp[['Total', 'Average', 'Percentage', 'Grade']] = performance
    


    # Top 3 performers
    print("\n TOP 3 PERFORMING STUDENTS:")
    top3 = df_temp.nlargest(3, 'Average')
    print(top3[['StudentID', 'Name', 'Class', 'Average', 'Grade']].to_string(index=False))
    
    # Weak students
    print("\n WEAK STUDENTS (Below 60%):")
    weak = df_temp[df_temp['Average'] < 60]
    if weak.empty:
        print("No weak students found. Great job!")
    else:
        print(weak[['StudentID', 'Name', 'Class', 'Average', 'Grade']].to_string(index=False))
    
    # Subject wise average
    print("\nSUBJECT-WISE AVERAGE MARKS:")
    subjects = ['Math', 'Science', 'English', 'History']
    for sub in subjects:
        avg = df[sub].mean()
        print(f"{sub:10} : {avg:.2f}")
    
    # Class wise performance
    print("\n CLASS-WISE PERFORMANCE:")
    class_perf = df_temp.groupby('Class')['Average'].mean().round(2)
    print(class_perf)
    
    print("\n" + "="*70)
    return df_temp
