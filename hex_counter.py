import tkinter as tk
from tkinter import ttk
import re

class HexCounterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("16进制数值计数器")
        self.root.geometry("900x600")
        self.root.minsize(600, 400)

        # 配置网格权重，使窗口可调整大小
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(2, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        self.create_widgets()

    def create_widgets(self):
        # 标题
        title_label = tk.Label(
            self.root,
            text="16进制数值计数器",
            font=("Microsoft YaHei", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=10)

        # 左侧面板 - 输入
        input_frame = tk.LabelFrame(
            self.root,
            text=" 输入区域 ",
            font=("Microsoft YaHei", 11),
            padx=10,
            pady=10
        )
        input_frame.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")
        input_frame.grid_columnconfigure(0, weight=1)
        input_frame.grid_rowconfigure(0, weight=1)

        # 输入文本框
        self.input_text = tk.Text(
            input_frame,
            wrap=tk.NONE,
            font=("Consolas", 11),
            padx=5,
            pady=5,
            undo=True
        )
        self.input_text.grid(row=0, column=0, sticky="nsew")

        # 输入区域滚动条
        input_scroll_y = tk.Scrollbar(input_frame, orient=tk.VERTICAL, command=self.input_text.yview)
        input_scroll_y.grid(row=0, column=1, sticky="ns")
        self.input_text.config(yscrollcommand=input_scroll_y.set)

        input_scroll_x = tk.Scrollbar(input_frame, orient=tk.HORIZONTAL, command=self.input_text.xview)
        input_scroll_x.grid(row=1, column=0, sticky="ew")
        self.input_text.config(xscrollcommand=input_scroll_x.set)

        # 中间面板 - 按钮
        button_frame = tk.Frame(self.root)
        button_frame.grid(row=1, column=1, pady=5)

        self.count_button = tk.Button(
            button_frame,
            text=">>\n计\n算\n个\n数\n>>",
            font=("Microsoft YaHei", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            width=8,
            height=5,
            command=self.calculate_counts
        )
        self.count_button.pack(pady=5)

        self.clear_button = tk.Button(
            button_frame,
            text="清空\n全部",
            font=("Microsoft YaHei", 10),
            bg="#f44336",
            fg="white",
            width=8,
            command=self.clear_all
        )
        self.clear_button.pack(pady=5)

        # 右侧面板 - 输出
        output_frame = tk.LabelFrame(
            self.root,
            text=" 输出结果（每行个数） ",
            font=("Microsoft YaHei", 11),
            padx=10,
            pady=10
        )
        output_frame.grid(row=1, column=2, padx=10, pady=5, sticky="nsew")
        output_frame.grid_columnconfigure(0, weight=1)
        output_frame.grid_rowconfigure(0, weight=1)

        # 输出文本框
        self.output_text = tk.Text(
            output_frame,
            wrap=tk.NONE,
            font=("Consolas", 11),
            padx=5,
            pady=5,
            bg="#f5f5f5"
        )
        self.output_text.grid(row=0, column=0, sticky="nsew")

        # 输出区域滚动条
        output_scroll_y = tk.Scrollbar(output_frame, orient=tk.VERTICAL, command=self.output_text.yview)
        output_scroll_y.grid(row=0, column=1, sticky="ns")
        self.output_text.config(yscrollcommand=output_scroll_y.set)

        # 复制按钮
        self.copy_button = tk.Button(
            output_frame,
            text="复制输出",
            font=("Microsoft YaHei", 10),
            bg="#2196F3",
            fg="white",
            width=10,
            command=self.copy_output
        )
        self.copy_button.grid(row=1, column=0, columnspan=2, pady=10)

        # 状态栏
        self.status_label = tk.Label(
            self.root,
            text="就绪 - 支持 SSD_SEND(0xE0,0xAB,0xBA) 或直接输入 E0 AB BA 格式，//后的内容将被忽略",
            font=("Microsoft YaHei", 9),
            anchor=tk.W,
            bd=1,
            relief=tk.SUNKEN
        )
        self.status_label.grid(row=2, column=0, columnspan=3, sticky="ew", padx=10, pady=5)

        # 绑定快捷键
        self.root.bind('<F5>', lambda e: self.calculate_counts())
        self.root.bind('<Control-l>', lambda e: self.clear_all())

    def calculate_counts(self):
        """计算每行16进制数值的个数，并输出格式：个数 + 提取的数值"""
        input_content = self.input_text.get("1.0", tk.END).strip()

        if not input_content:
            self.output_text.delete("1.0", tk.END)
            self.status_label.config(text="提示: 输入为空")
            return

        lines = input_content.split('\n')
        results = []
        total_count = 0

        for line_num, line in enumerate(lines, 1):
            # 移除 // 后面的注释内容
            if '//' in line:
                line = line.split('//')[0]

            # 提取所有 0x 开头的16进制数值
            # 匹配 0x 或 0X 后跟2位16进制字符
            hex_values = re.findall(r'0[xX]([0-9a-fA-F]{2})', line)

            # 如果没找到 0x 格式的，尝试直接提取2位16进制数值
            if not hex_values:
                # 先提取所有2位16进制字符对（包括带0x前缀和不带前缀的）
                # 匹配 0xNN 或 NN 格式
                hex_values = re.findall(r'0[xX]([0-9a-fA-F]{2})', line)
                if not hex_values:
                    # 如果还是没有，直接提取所有2位连续的16进制字符
                    cleaned_line = re.sub(r'[^0-9a-fA-F]', '', line)
                    hex_values = [cleaned_line[i:i+2] for i in range(0, len(cleaned_line), 2) if len(cleaned_line[i:i+2]) == 2]

            if not hex_values:
                # 空行或没有有效数值
                continue

            # 计算个数
            count = len(hex_values)
            total_count += count

            # 格式化为2位16进制数 + 提取的数值
            count_hex = f"{count:02X}"
            values_str = ' '.join([v.upper() for v in hex_values])
            result_line = f"{count_hex} {values_str}"
            results.append(result_line)

        # 显示结果
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", '\n'.join(results))

        # 更新状态栏
        self.status_label.config(
            text=f"计算完成 - 共 {len(lines)} 行，总计 {total_count} 个数值"
        )

    def clear_all(self):
        """清空所有内容"""
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.status_label.config(text="已清空 - 请在左侧输入16进制数值")

    def copy_output(self):
        """复制输出内容到剪贴板"""
        output_content = self.output_text.get("1.0", tk.END).strip()
        if output_content:
            self.root.clipboard_clear()
            self.root.clipboard_append(output_content)
            self.status_label.config(text="已复制输出内容到剪贴板")
        else:
            self.status_label.config(text="提示: 输出内容为空，无法复制")


def main():
    root = tk.Tk()
    app = HexCounterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
