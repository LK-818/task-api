import os
import pandas as pd


def validate_file_path(file_path):
    """验证文件路径是否存在"""
    if not os.path.exists(file_path):
        print(f"错误: 文件 {file_path} 不存在")
        return False
    if not file_path.endswith('.xlsx') and not file_path.endswith('.xls'):
        print("错误: 只支持.xlsx和.xls格式的Excel文件")
        return False
    return True


def validate_output_path(output_path):
    """验证输出文件路径"""
    if not output_path.endswith('.xlsx') and not output_path.endswith('.xls'):
        print("错误: 输出文件必须是.xlsx或.xls格式")
        return False
    
    # 确保输出目录存在
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir)
            print(f"创建输出目录: {output_dir}")
        except Exception as e:
            print(f"创建输出目录失败: {e}")
            return False
    return True


def get_file_size(file_path):
    """获取文件大小"""
    try:
        size = os.path.getsize(file_path)
        return size
    except Exception as e:
        print(f"获取文件大小失败: {e}")
        return None


def print_data_info(data):
    """打印数据基本信息"""
    if isinstance(data, pd.DataFrame):
        print(f"数据形状: {data.shape}")
        print(f"列名: {list(data.columns)}")
        print(f"数据类型:")
        print(data.dtypes)
    else:
        print("错误: 输入不是DataFrame对象")