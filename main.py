from Student_analytics import *   
import os
from datetime import datetime    

def main():
    """Main function that shows menu and runs the program"""
    print(" TEYZIX CORE - Student Analytics System")
    print("="*55)
    
    # Load data when program starts
    df = load_data()
    
    while True:
        print("\n" + "-"*50)
        print("MAIN MENU")
        print("-"*50)
        print("1. View All Students")
        print("2. Add New Student")
        print("3. Update Student Marks")
        print("4. Delete Student")
        print("5. Show Analytics Dashboard")
        print("6. Generate Full Report")
        print("7. Export Class-wise Reports")
        print("8. Save & Exit")
        print("-"*50)
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            view_all_students(df)
        elif choice == '2':
            df = add_student(df)
        elif choice == '3':
            df = update_student(df)
        elif choice == '4':
            df = delete_student(df)
        elif choice == '5':
            generate_analytics(df)
        elif choice == '6':
            generate_full_report(df)
        elif choice == '7':
            export_class_reports(df)
        elif choice == '8':
            save_data(df)                    # Save before exiting
            print("\n Thank you for using TEYZIX CORE Student Analytics System!")
            print("Goodbye!")
            break
        else:
            print(" Invalid choice! Please enter a number between 1 to 8.")

# ====================== REPORT FUNCTIONS ======================

def generate_full_report(df):
    """Generate a complete summary report"""
    print("\nGenerating Full Report...")
    df_report = generate_analytics(df)   # This also prints analytics
    
    # Create nice report text
    report_text = f"""
TEYZIX CORE - FULL PERFORMANCE REPORT
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Total Students     : {len(df_report)}
Overall Class Average : {df_report['Average'].mean():.2f}%

DETAILED STUDENT RECORDS:
{ df_report.to_string(index=False) }
    """
    
    with open("full_report.txt", "w") as f:
        f.write(report_text)
    
    print("\n Full Report saved successfully as 'full_report.txt'")
    print("You can open this file to see complete summary.")

def export_class_reports(df):
    """Export separate report for each class"""
    print("\nExporting Class-wise Reports...")
    
    df_temp = df.copy()
    # Calculate performance
    performance = df_temp.apply(lambda row: calculate_performance(row), axis=1, result_type='expand')
    df_temp[['Total', 'Average', 'Percentage', 'Grade']] = performance
    
    # Create reports folder if not exists
    os.makedirs("reports", exist_ok=True)
    
    # Export each class separately
    for class_name in sorted(df_temp['Class'].unique()):
        class_df = df_temp[df_temp['Class'] == class_name]
        filename = f"reports/Class_{class_name}_Report.txt"
        
        with open(filename, "w") as f:
            f.write(f"CLASS {class_name} PERFORMANCE REPORT\n")
            f.write("="*50 + "\n")
            f.write(class_df.to_string(index=False))
        
        print(f" Report created: {filename}")

# Run the program
if __name__ == "__main__":
    main()