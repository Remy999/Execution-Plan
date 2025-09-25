# -*- coding: utf-8 -*-
"""
Created on Thu Aug 28 11:11:34 2025

@author: aminaga_t02
"""

# -*- coding: utf-8 -*-
"""
Created on Fri Aug 22 12:17:09 2025

@author: aminaga_t02
"""

# -*- coding: utf-8 -*-
"""
Created on Tue Aug 19 13:38:42 2025

@author: aminaga_t02
"""

import pyautogui
import time

# 緊急停止用のホットキー（マウスを左上に持っていくと停止）
pyautogui.FAILSAFE = True


# ===== 共通処理の関数化 =====
def press_tab(n, interval=0.1, wait=0.3):
    """TABをn回押す"""
    pyautogui.press('tab', presses=n, interval=interval)
    time.sleep(wait)

def press_enter(wait=0.2):
    """ENTERを押す"""
    pyautogui.press('enter')
    time.sleep(wait)

def press_space(wait=0.2):
    """SPACEを押す"""
    pyautogui.press('space')
    time.sleep(wait)


# ===== メイン処理 =====
time.sleep(8)  # 実行前に8秒待機

# 一括選択を選ぶ
press_tab(4)
press_enter()

# 相鉄ホテルマネジメントを選ぶ
press_tab(16)
press_enter()

# 役員を選ぶ
press_tab(1)
press_enter()

# 社長を選ぶ
press_tab(1)
press_space()

#決裁者設定
press_tab(18)
press_enter()

#回付先を設定
press_tab(11)
press_enter()
time.sleep(1)


# 一括選択を選ぶ（再度）
time.sleep(1)
press_enter()
press_tab(4)
press_enter()

# 相鉄ホテルマネジメントを選ぶ
time.sleep(1)
press_tab(16)
press_enter()

# 運営本部を選ぶ
press_tab(2)
press_enter()

# 運営業務部を選ぶ
press_tab(2)
press_enter()

#IT担当を選ぶ
press_tab(2)
press_enter()

#宮根さんを選ぶ
press_tab(1)
press_space()

#事前審議者設定
press_tab(33)
press_enter()

#回付先を設定
press_tab(7)
press_enter()
time.sleep(1)

# 一括選択を選ぶ（再度）
time.sleep(1)
press_enter()
press_tab(4)
press_enter()

# 相鉄ホテルマネジメントを選ぶ
time.sleep(1)
press_tab(16)
press_enter()

# 運営本部を選ぶ
press_tab(2)
press_enter()

# 運営業務部を選ぶ
press_tab(2)
press_enter()

#IT担当を選ぶ
press_tab(2)
press_enter()

#齋藤さんを選ぶ
press_tab(2)
press_space()

#立案者設定
press_tab(33)
press_enter()

#回付先を設定
press_tab(6)
press_enter()
time.sleep(1)

# 一括選択を選ぶ（再度）
time.sleep(1)
press_enter()
press_tab(4)
press_enter()

# 相鉄ホテルマネジメントを選ぶ
time.sleep(1)
press_tab(16)
press_enter()

# 運営本部を選ぶ
press_tab(2)
press_enter()

# 運営業務部を選ぶ
press_tab(2)
press_enter()

#IT担当を選ぶ
press_tab(2)
press_enter()

#榎田さんを選ぶ
press_tab(3)
press_space()

#立案者設定
press_tab(33)
press_enter()

#回付先を設定
press_tab(5)
press_enter()
time.sleep(1)

#審議者設定
# 一括選択を選ぶ（再度）
time.sleep(1)
press_enter()
press_tab(4)
press_enter()

# 相鉄ホテルマネジメントを選ぶ
time.sleep(1)
press_tab(16)
press_enter()

# 役員を選ぶ
press_tab(1)
press_enter()

#星田さんを選ぶ
press_tab(2)
press_space()

#西田さんを選ぶ
press_tab(1)
press_space()


# 運営本部を選ぶ
press_tab(1)
press_enter()

# 運営部を選ぶ
press_tab(1)
press_enter()

#中村部長を選ぶ
press_tab(15)
press_space()

# 経営管理本部を選ぶ
press_tab(6)
press_enter()

# 企画部を選ぶ
press_tab(1)
press_enter()

# 企画担当を選ぶ
press_tab(1)
press_enter()

#中川さんを選ぶ
press_tab(2)
press_space()

#紀さんを選ぶ
press_tab(4)
press_space()

# 企画部を選ぶ
press_tab(3)
press_enter()

#楢山さんを選ぶ
press_tab(1)
press_space()

#鈴木さんを選ぶ
press_tab(1)
press_space()

#審議者設定
press_tab(31)
press_enter()

#回付先を設定
press_tab(4)
press_enter()
time.sleep(1)

#回覧者設定
# 一括選択を選ぶ（再度）
time.sleep(1)
press_enter()
press_tab(4)
press_enter()

# 相鉄ホテルマネジメントを選ぶ
time.sleep(1)
press_tab(16)
press_enter()

# 運営本部を選ぶ
press_tab(2)
press_enter()

# 運営業務部を選ぶ
press_tab(2)
press_enter()

#IT担当を選ぶ
press_tab(2)
press_enter()

#長島さんを選ぶ
press_tab(5)
press_space()

#道山さんを選ぶ
press_tab(3)
press_space()

# 運営本部を選ぶ
press_tab(8)
press_enter()

#経理部を選ぶ
press_tab(4)
press_enter()

#岡田さんを選ぶ
press_tab(3)
press_space()

#上野さんを選ぶ
press_tab(1)
press_space()

#石川さんを選ぶ
press_tab(1)
press_space()

#角田さんを選ぶ
press_tab(1)
press_space()

#楠さんを選ぶ
press_tab(1)
press_space()

#決裁後設定
press_tab(28)
press_enter()

#回付先を設定
press_tab(2)
press_enter()
time.sleep(1)

# 一括選択を選ぶ（再度）
time.sleep(1)
press_enter()
press_tab(4)
press_enter()

# 相鉄ビジネスサービスを選ぶ
press_tab(6)
press_enter()

# 経理財務担当を選ぶ
press_tab(4)
press_enter()

# 第２決算ユニットを選ぶ
press_tab(3)
press_enter()

#三橋さんを選ぶ
press_tab(3)
press_space()

#荒川さんを選ぶ
press_tab(2)
press_space()

#増田さんを選ぶ
press_tab(4)
press_space()

#決裁後設定
press_tab(42)
press_enter()

#回付先を設定
press_tab(2)
press_enter()
time.sleep(1)

# 監査役を選ぶ
#time.sleep(1)
#press_enter()
#press_tab(3)
#press_space()


# ===== 追加処理 =====
pyautogui.alert("監査役のチェックと統括支配人は自分で選んでください")










        