#!/usr/bin/env python3
import re
import sys

def hex_to_dec(match):
    hex_value = match.group(0)
    # 移除 < 和 > 以及 0x 前缀
    hex_num = hex_value[1:-1]  # 移除 <>
    if hex_num.startswith('0x'):
        hex_num = hex_num[2:]  # 移除 0x
    
    # 转换为十进制
    try:
        dec_value = int(hex_num, 16)
        return f'<{dec_value}>'
    except ValueError:
        return hex_value

def convert_file(input_file, output_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # 匹配 <0x...> 格式的十六进制数
    pattern = r'<0x[0-9a-fA-F]+>'
    converted_content = re.sub(pattern, hex_to_dec, content)
    
    with open(output_file, 'w') as f:
        f.write(converted_content)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python3 convert_hex.py input.dts output.dts')
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    convert_file(input_file, output_file)
    print(f'Conversion completed. Output written to {output_file}')