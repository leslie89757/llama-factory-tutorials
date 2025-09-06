#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Qwen API 配置模块
支持通义千问 API 的完整配置和使用
作者: leslie (leslie89757@126.com)
"""

import os
import json
import requests
from typing import Dict, List, Optional, Union
from pathlib import Path


class QwenAPIConfig:
    """Qwen API 配置类"""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        初始化 Qwen API 配置
        
        Args:
            config_path: 配置文件路径，如果为 None 则使用默认配置
        """
        self.config = self._load_config(config_path)
        self._validate_config()
    
    def _load_config(self, config_path: Optional[str] = None) -> Dict:
        """加载配置"""
        if config_path and os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # 默认配置
        return {
            "api_key": "sk-9e4576c661f2409d98431160730513d9",
            "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
            "model": "qwen-turbo",
            "temperature": 0.7,
            "max_tokens": 2048,
            "timeout": 60,
            "retry_times": 3,
            "retry_delay": 1
        }
    
    def _validate_config(self):
        """验证配置"""
        required_keys = ['api_key', 'base_url', 'model']
        for key in required_keys:
            if key not in self.config or not self.config[key]:
                raise ValueError(f"配置项 {key} 不能为空")
    
    @property
    def api_key(self) -> str:
        return self.config['api_key']
    
    @property
    def base_url(self) -> str:
        return self.config['base_url']
    
    @property
    def model(self) -> str:
        return self.config['model']
    
    def get_headers(self) -> Dict[str, str]:
        """获取请求头"""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def save_config(self, path: str):
        """保存配置到文件"""
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)


class QwenAPIClient:
    """Qwen API 客户端"""
    
    def __init__(self, config: QwenAPIConfig):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(config.get_headers())
    
    def chat_completion(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> Dict:
        """
        聊天补全接口
        
        Args:
            messages: 消息列表
            model: 模型名称
            temperature: 温度参数
            max_tokens: 最大token数
            stream: 是否流式输出
            
        Returns:
            API 响应结果
        """
        payload = {
            "model": model or self.config.model,
            "messages": messages,
            "temperature": temperature or self.config.config.get('temperature', 0.7),
            "max_tokens": max_tokens or self.config.config.get('max_tokens', 2048),
            "stream": stream
        }
        
        try:
            response = self.session.post(
                f"{self.config.base_url}/chat/completions",
                json=payload,
                timeout=self.config.config.get('timeout', 60)
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            raise Exception(f"API 请求失败: {str(e)}")
    
    def test_connection(self) -> bool:
        """测试 API 连接"""
        try:
            messages = [{"role": "user", "content": "你好"}]
            response = self.chat_completion(messages, max_tokens=10)
            return 'choices' in response
        except Exception:
            return False
    
    def get_model_list(self) -> List[Dict]:
        """获取可用模型列表"""
        try:
            response = self.session.get(
                f"{self.config.base_url}/models",
                timeout=self.config.config.get('timeout', 60)
            )
            response.raise_for_status()
            return response.json().get('data', [])
        except Exception as e:
            print(f"获取模型列表失败: {str(e)}")
            return []


# 支持的 Qwen 模型列表
QWEN_MODELS = {
    "qwen-turbo": {
        "name": "Qwen-Turbo",
        "description": "通用对话模型，平衡性能和成本",
        "context_length": 6000,
        "cost_per_1k_tokens": 0.003
    },
    "qwen-plus": {
        "name": "Qwen-Plus",
        "description": "增强版模型，更强的推理能力",
        "context_length": 30000,
        "cost_per_1k_tokens": 0.008
    },
    "qwen-max": {
        "name": "Qwen-Max",
        "description": "最强版本，最高精度",
        "context_length": 6000,
        "cost_per_1k_tokens": 0.02
    },
    "qwen-max-longcontext": {
        "name": "Qwen-Max-LongContext",
        "description": "长文本处理版本",
        "context_length": 28000,
        "cost_per_1k_tokens": 0.02
    }
}


def create_default_config():
    """创建默认配置文件"""
    config_dir = Path("./config")
    config_dir.mkdir(exist_ok=True)
    
    config = QwenAPIConfig()
    config.save_config(config_dir / "qwen_config.json")
    print(f"✅ 默认配置已创建: {config_dir / 'qwen_config.json'}")


def test_qwen_api():
    """测试 Qwen API"""
    print("🔍 测试 Qwen API 连接...")
    
    config = QwenAPIConfig()
    client = QwenAPIClient(config)
    
    if client.test_connection():
        print("✅ Qwen API 连接成功！")
        
        # 获取模型列表
        models = client.get_model_list()
        if models:
            print(f"📋 可用模型数量: {len(models)}")
        
        return True
    else:
        print("❌ Qwen API 连接失败")
        return False


def interactive_chat():
    """交互式聊天"""
    print("💬 启动 Qwen 交互式聊天 (输入 'quit' 退出)")
    
    config = QwenAPIConfig()
    client = QwenAPIClient(config)
    
    messages = []
    
    while True:
        user_input = input("\n👤 用户: ")
        if user_input.lower() in ['quit', 'exit', 'q']:
            break
        
        messages.append({"role": "user", "content": user_input})
        
        try:
            response = client.chat_completion(messages)
            assistant_message = response['choices'][0]['message']['content']
            messages.append({"role": "assistant", "content": assistant_message})
            
            print(f"🤖 助手: {assistant_message}")
            
        except Exception as e:
            print(f"❌ 请求失败: {str(e)}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Qwen API 工具")
    parser.add_argument("--test", action="store_true", help="测试 API 连接")
    parser.add_argument("--chat", action="store_true", help="启动交互式聊天")
    parser.add_argument("--create-config", action="store_true", help="创建默认配置")
    
    args = parser.parse_args()
    
    if args.create_config:
        create_default_config()
    elif args.test:
        test_qwen_api()
    elif args.chat:
        interactive_chat()
    else:
        print("使用 --help 查看帮助信息")