import pandas as pd
import matplotlib.pyplot as plt
from Student_analytics import load_data, calculate_performance

def create_visualizations():
    df = load_data()
    df[['Total', 'Average', 'Percentage', 'Grade']] = df.apply(
        lambda row: pd.Series(calculate_performance(row)), axis=1)
    
    plt.figure(figsize=(12, 5))
    
    # Subject Averages
    plt.subplot(1, 2, 1)
    subjects = ['Math', 'Science', 'English', 'History']
    avg = [df[s].mean() for s in subjects]
    plt.bar(subjects, avg, color=['blue','green','orange','red'])
    plt.title('Subject-wise Average Marks')
    plt.ylabel('Average Marks')
    plt.ylim(0, 100)
    
    # Class Performance
    plt.subplot(1, 2, 2)
    class_avg = df.groupby('Class')['Average'].mean()
    plt.bar(class_avg.index.astype(str), class_avg.values, color='purple')
    plt.title('Class-wise Average Performance')
    plt.xlabel('Class')
    plt.ylabel('Average %')
    plt.ylim(0, 100)
    
    plt.tight_layout()
    plt.savefig('performance_visualization.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Charts saved as 'performance_visualization.png'")

if __name__ == "__main__":
    create_visualizations()