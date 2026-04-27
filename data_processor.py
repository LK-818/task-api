import pandas as pd

class DataProcessor:
    def __init__(self):
        self.data = None
    
    def read_excel(self, file_path):
        try:
            self.data = pd.read_excel(file_path)
            print(f"成功读取文件: {file_path}")
            print(f"数据形状: {self.data.shape}")
            return True
        except Exception as e:
            print(f"读取文件失败: {e}")
            return False
    
    def detect_null(self):
        if self.data is None:
            print("没有数据，请先读取文件")
            return None
        
        null_counts = self.data.isnull().sum()
        print("空值检测结果:")
        print(null_counts[null_counts > 0])
        return null_counts
    
    def fill_null(self, method='mean', value=None):
        if self.data is None:
            print("没有数据，请先读取文件")
            return False
        
        try:
            if method == 'mean':
                self.data = self.data.fillna(self.data.mean())
            elif method == 'median':
                self.data = self.data.fillna(self.data.median())
            elif method == 'mode':
                self.data = self.data.fillna(self.data.mode().iloc[0])
            elif method == 'value' and value is not None:
                self.data = self.data.fillna(value)
            else:
                print("无效的填充方法")
                return False
            
            print(f"使用{method}方法填充空值")
            return True
        except Exception as e:
            print(f"填充空值失败: {e}")
            return False
    
    def remove_duplicates(self):
        if self.data is None:
            print("没有数据，请先读取文件")
            return False
        
        initial_shape = self.data.shape
        self.data = self.data.drop_duplicates()
        final_shape = self.data.shape
        removed_count = initial_shape[0] - final_shape[0]
        
        print(f"删除了 {removed_count} 个重复行")
        print(f"数据形状从 {initial_shape} 变为 {final_shape}")
        return True
    
    def calculate_statistics(self):
        if self.data is None:
            print("没有数据，请先读取文件")
            return None
        
        print("基础统计计算结果:")
        statistics = self.data.describe()
        print(statistics)
        return statistics
    
    def save_to_excel(self, output_path):
        if self.data is None:
            print("没有数据，请先读取文件")
            return False
        
        try:
            self.data.to_excel(output_path, index=False)
            print(f"成功保存处理后的数据到: {output_path}")
            return True
        except Exception as e:
            print(f"保存文件失败: {e}")
            return False