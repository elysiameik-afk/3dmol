# 定义输入文件名和输出文件名
input_filename = '/root/autodl-tmp/Rag2Mol/src/logs/train_2025_10_08__16_16_31/log.txt'
output_filename = '/root/autodl-tmp/Rag2Mol/src/logs/train_2025_10_08__16_16_31/evaluate_log.txt'

# 创建一个空列表，用于存储所有包含 "Evaluate Epoch" 的行
evaluate_lines = []

try:
    # 打开原始日志文件进行读取
    # 使用 'with' 语句可以确保文件在使用后被正确关闭
    with open(input_filename, 'r', encoding='utf-8') as infile:
        # 逐行读取文件内容
        for line in infile:
            # 检查当前行是否包含 "Evaluate Epoch" 字符串
            if 'Evaluate Epoch' in line:
                # 如果包含，则将该行添加到列表中
                evaluate_lines.append(line)

    # 打开新的日志文件进行写入
    with open(output_filename, 'w', encoding='utf-8') as outfile:
        # 将列表中存储的所有行一次性写入新文件
        outfile.writelines(evaluate_lines)

    print(f"处理完成！已将所有 'Evaluate Epoch' 行提取并保存到文件：{output_filename}")

except FileNotFoundError:
    print(f"错误：找不到文件 '{input_filename}'。请确保该文件与脚本在同一目录下。")
except Exception as e:
    print(f"发生了一个错误：{e}")