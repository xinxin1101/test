# 猜数字小游戏

一个简单的猜数字游戏，玩家需要猜测一个随机生成的数字。

## 游戏玩法

1. 游戏会随机生成一个 1-100 之间的秘密数字
2. 玩家需要输入自己的猜测
3. 系统会提示猜测是"太大"、"太小"还是"正确"
4. 玩家有有限次数的尝试机会
5. 猜中数字或尝试次数用完游戏结束

## 运行游戏

要运行猜数字游戏，请执行以下命令：

```bash
python3 game.py
```

## 函数接口说明

### `check_guess(secret, guess)`

检查玩家猜测与秘密数字的关系。

**参数：**
- `secret` (int): 秘密数字
- `guess` (int): 玩家的猜测

**返回值：**
- `str`: 返回以下字符串之一：
  - `"correct"` - 猜测正确
  - `"too high"` - 猜测太大
  - `"too low"` - 猜测太小

**示例：**
```python
result = check_guess(50, 30)  # 返回 "too low"
result = check_guess(50, 70)  # 返回 "too high"
result = check_guess(50, 50)  # 返回 "correct"
```

### `generate_secret()`

生成一个随机秘密数字。

**参数：**
- 无

**返回值：**
- `int`: 返回 1-100 之间的随机整数

**示例：**
```python
secret_number = generate_secret()  # 例如返回 42
```

## 测试方法

项目包含单元测试，用于验证游戏函数的正确性。

运行测试：

```bash
python3 test_game.py
```

测试文件 `test_game.py` 包含以下测试用例：

1. `test_check_guess_correct()` - 测试正确猜测
2. `test_check_guess_too_high()` - 测试猜测太大
3. `test_check_guess_too_low()` - 测试猜测太小
4. `test_generate_secret_range()` - 测试生成的数字在有效范围内

## 项目结构

```
.
├── README.md          # 项目说明文档
├── game.py           # 主游戏程序
├── test_game.py      # 单元测试文件
└── requirements.txt  # 依赖包列表（可选）
```

## 依赖要求

- Python 3.6 或更高版本
- 无需额外依赖包（除非使用特定随机数生成器）

## 游戏示例

```
欢迎来到猜数字游戏！
我已经想好了一个 1-100 之间的数字。
你有 10 次机会猜中它。

第 1 次尝试：50
太小了！

第 2 次尝试：75
太大了！

第 3 次尝试：62
恭喜！你猜对了！
秘密数字是 62。
你用了 3 次尝试。
```