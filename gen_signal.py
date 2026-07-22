#!/usr/bin/env python
"""每日推荐报告 -> JSON 信号文件"""
import os, re, json, sys

REPORT = os.path.join(os.path.dirname(__file__), '..', 'stock-reports', 'latest.md')
OUTPUT = os.path.join(os.path.dirname(__file__), 'signal.json')

def parse():
    if not os.path.exists(REPORT):
        json.dump({"error": "无数据"}, open(OUTPUT, 'w'), ensure_ascii=False)
        return
    
    with open(REPORT, 'r', encoding='utf-8') as f:
        text = f.read()
    
    if '无推荐' in text:
        json.dump({"error": "今日无推荐"}, open(OUTPUT, 'w'), ensure_ascii=False)
        return
    
    # 提取股票信息
    name_match = re.search(r'### (.+?) \((.+?)\)', text)
    score_match = re.search(r'综合评分\*\*: (\d+)', text)
    pe_match = re.search(r'PE / PB \| ([\d.]+) / ([\d.]+)', text)
    rsi_match = re.search(r'RSI / MFI \| ([\d.]+)', text)
    entry_match = re.search(r'进场价 \| ([\d.]+)', text)
    stop_match = re.search(r'止损价 \| ([\d.]+)', text)
    target_match = re.search(r'止盈价 \| ([\d.]+)', text)
    rr_match = re.search(r'盈亏比 \| ([\d.]+)', text)
    
    signal = {
        "name": name_match.group(1) if name_match else "?",
        "code": name_match.group(2) if name_match else "?",
        "score": int(score_match.group(1)) if score_match else 0,
        "pe": float(pe_match.group(1)) if pe_match else 0,
        "pb": float(pe_match.group(2)) if pe_match else 0,
        "rsi": float(rsi_match.group(1)) if rsi_match else 0,
        "entry": float(entry_match.group(1)) if entry_match else 0,
        "stop": float(stop_match.group(1)) if stop_match else 0,
        "target": float(target_match.group(1)) if target_match else 0,
        "rr": float(rr_match.group(1)) if rr_match else 0,
    }
    
    with open(OUTPUT, 'w', encoding='utf-8') as f:
        json.dump(signal, f, ensure_ascii=False)
    
    print(f"信号已生成: {signal['name']} {signal['code']} {signal['score']}分")

if __name__ == '__main__':
    parse()
