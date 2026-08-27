#!/usr/bin/env python3
"""
猜数字游戏测试模块
使用 unittest 测试 game.py 中的函数
"""

import unittest
import game


class TestCheckGuess(unittest.TestCase):
    """测试 check_guess 函数"""
    
    def test_correct_guess(self):
        """测试猜对的情况"""
        # 当猜测等于秘密数字时，应该返回 'correct'
        self.assertEqual(game.check_guess(5, 5), 'correct')
        self.assertEqual(game.check_guess(1, 1), 'correct')
        self.assertEqual(game.check_guess(10, 10), 'correct')
    
    def test_too_low_guess(self):
        """测试猜小的情况"""
        # 当猜测小于秘密数字时，应该返回 'too low'
        self.assertEqual(game.check_guess(5, 3), 'too low')
        self.assertEqual(game.check_guess(10, 1), 'too low')
        self.assertEqual(game.check_guess(8, 7), 'too low')
    
    def test_too_high_guess(self):
        """测试猜大的情况"""
        # 当猜测大于秘密数字时，应该返回 'too high'
        self.assertEqual(game.check_guess(5, 7), 'too high')
        self.assertEqual(game.check_guess(1, 5), 'too high')
        self.assertEqual(game.check_guess(3, 10), 'too high')


class TestGenerateSecret(unittest.TestCase):
    """测试 generate_secret 函数"""
    
    def test_generate_secret_range(self):
        """测试生成的数字在 1 到 10 范围内"""
        # 多次生成随机数，确保都在范围内
        for _ in range(100):  # 测试多次以确保随机性
            secret = game.generate_secret()
            self.assertGreaterEqual(secret, 1, 
                                   f"生成的数字 {secret} 应该大于等于 1")
            self.assertLessEqual(secret, 10, 
                                f"生成的数字 {secret} 应该小于等于 10")
    
    def test_generate_secret_is_integer(self):
        """测试生成的数字是整数"""
        secret = game.generate_secret()
        self.assertIsInstance(secret, int, 
                             f"生成的数字 {secret} 应该是整数类型")


if __name__ == '__main__':
    unittest.main()