# -*- coding: utf-8 -*-
import sys
import re

with open('scratch/all_157_mechanics.txt', 'r', encoding='utf-8') as f:
    text = f.read()

entries = text.strip().split('=== CASE ')

categories = {
    '奉仕系（キャラが助手に奉仕する）': [],
    '受け系（助手がキャラに行う／キャラがされる）': [],
    '相互系（助手とキャラがお互いに行う）': [],
    '協力系（助手とキャラの二人でマスターに奉仕する）': [],
    '単独二本系（キャラ一人がマスターと助手の両方に奉仕する）': [],
    '同伴・日常系（三人または二人で何か楽しむ）': [],
    '特殊・道具・SM系': []
}

# Detailed classification logic based on ERB/COMF and TRAIN_MESSAGE
# We will inspect each case and categorize it accurately.
