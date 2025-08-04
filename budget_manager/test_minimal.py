#!/usr/bin/env python3
"""Test minimal pour identifier le problème de police"""

import tkinter as tk
from tkinter import ttk

def test_minimal():
    root = tk.Tk()
    root.title("Test Minimal")
    
    # Test 1: Label simple
    label1 = ttk.Label(root, text="Test simple")
    label1.pack()
    
    # Test 2: Police avec configure
    label2 = ttk.Label(root, text="Test avec configure")
    try:
        label2.configure(font=("Segoe UI", 12, "bold"))
        print("✓ Configure font: OK")
    except Exception as e:
        print(f"✗ Configure font error: {e}")
    label2.pack()
    
    # Test 3: Police directe
    try:
        label3 = ttk.Label(root, text="Test direct", font=("Segoe UI", 12, "bold"))
        label3.pack()
        print("✓ Direct font: OK")
    except Exception as e:
        print(f"✗ Direct font error: {e}")
    
    # Test 4: Police alternative
    try:
        label4 = ttk.Label(root, text="Test Arial", font=("Arial", 12, "bold"))
        label4.pack()
        print("✓ Arial font: OK")
    except Exception as e:
        print(f"✗ Arial font error: {e}")
    
    root.mainloop()

if __name__ == "__main__":
    test_minimal()
