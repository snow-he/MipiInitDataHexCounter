# 16进制数值计数器

一个Windows桌面应用程序，用于从输入中提取16进制数值并输出带计数的结果。

## 功能

- **左侧输入**：支持两种格式
  - C代码格式：`SSD_SEND(0xE0,0xAB,0xBA);`
  - 直接格式：`E0 AB BA`
- **右侧输出**：显示每行的个数（2位16进制）+ 提取的数值
- **自动忽略注释**：`//` 后的内容会被忽略
- **复制功能**：一键复制输出内容到剪贴板

## 示例

### 示例1：C代码格式
输入：
```c
SSD_SEND(0xE0,0xAB,0xBA);
SSD_SEND(0xB1,0x10,0x01,0x47,0xFF);
SSD_SEND(0xB4,0x33,0x30,0x04);//30-E0
```

输出：
```
03 E0 AB BA
05 B1 10 01 47 FF
04 B4 33 30 04
```

### 示例2：直接输入格式
输入：
```
E0 AB BA
B1 10 01 47 FF
C1 54 94 02 85 9F 00 6F 00 54 00
```

输出：
```
03 E0 AB BA
05 B1 10 01 47 FF
0B C1 54 94 02 85 9F 00 6F 00 54 00
```

## 运行方式

### 方式1：直接运行Python脚本
```bash
python hex_counter.py
```

### 方式2：使用批处理文件
双击 `run.bat` 启动

## 快捷键

- **F5**: 计算个数
- **Ctrl+L**: 清空全部

## 打包为EXE（可选）

如需生成独立的EXE文件，可以使用PyInstaller：

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name HexCounter hex_counter.py
```

打包后的EXE文件将在 `dist` 目录中生成。

## 系统要求

- Windows 7/8/10/11
- Python 3.6+ (如直接运行Python脚本)
