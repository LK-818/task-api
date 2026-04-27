import argparse
from data_processor import DataProcessor


def main():
    parser = argparse.ArgumentParser(description='Excel数据处理工具')
    parser.add_argument('input_file', help='输入Excel文件路径')
    parser.add_argument('--output', '-o', help='输出Excel文件路径')
    parser.add_argument('--detect-null', action='store_true', help='检测空值')
    parser.add_argument('--fill-null', choices=['mean', 'median', 'mode', 'value'], help='填充空值的方法')
    parser.add_argument('--fill-value', help='当fill-null为value时，指定填充值')
    parser.add_argument('--remove-duplicates', action='store_true', help='删除重复行')
    parser.add_argument('--calculate-stats', action='store_true', help='计算基础统计信息')
    
    args = parser.parse_args()
    
    processor = DataProcessor()
    
    # 读取文件
    if not processor.read_excel(args.input_file):
        return
    
    # 检测空值
    if args.detect_null:
        processor.detect_null()
    
    # 填充空值
    if args.fill_null:
        if args.fill_null == 'value' and args.fill_value is None:
            print('使用value方法填充时，必须指定--fill-value参数')
            return
        processor.fill_null(method=args.fill_null, value=args.fill_value)
    
    # 删除重复行
    if args.remove_duplicates:
        processor.remove_duplicates()
    
    # 计算统计信息
    if args.calculate_stats:
        processor.calculate_statistics()
    
    # 保存文件
    if args.output:
        processor.save_to_excel(args.output)


if __name__ == '__main__':
    main()