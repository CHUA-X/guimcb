#!/usr/bin/python3
# guimcb.pyw ——可更新的带GUI界面的多重剪贴板

import shelve
import pymsgbox
import pyperclip

with shelve.open('guimcb') as mcbShelf:
    # 保存关键字
    def save_content(key):
        mcbShelf[key] = pyperclip.paste()
        pymsgbox.alert(f'剪贴板中“{mcbShelf[key]}”内容已用关键字“{key}”保存。', 'guimcb.pyw')


    # 列出关键字
    def list_content():
        texts = str(list(mcbShelf.keys()))
        pymsgbox.alert(f'现保存的关键字有：{texts}', 'guimcb.pyw')


    # 加载关键字
    def load_content(key):
        if key in mcbShelf:
            pyperclip.copy(mcbShelf[key])
            pymsgbox.alert(f'关键字“{key}”中内容“{mcbShelf[key]}”已复制到剪贴板。', 'guimcb.pyw')
        else:
            change = pymsgbox.confirm('没有这个关键字，是否保存？', 'guimcb.pyw', buttons=['确定', '取消'])
            if change == '确定':
                save_content(key)


    # 删除单个关键字
    def del_content(key):
        if key in mcbShelf:
            warn = pymsgbox.confirm(f'如果执行此操作，关键字“{key}”将被删除！\n确定删除吗？', '警告：', buttons=['确定', '取消'])
            if warn == '确定':
                del mcbShelf[key]
                pymsgbox.alert(f'删除关键字“{key}”成功！', 'guimcb.pyw')
            else:
                pymsgbox.alert('该操作已被用户取消。', 'guimcb.pyw')
        else:
            pymsgbox.alert(f'“{key}”关键字不存在！', 'guimcb.pyw')


    # 删除所有关键字
    def clear_all_content():
        warn = pymsgbox.confirm('如果执行此操作，所有关键字将被删除！\n确定删除吗？', '警告：', buttons=['确定', '取消'])
        if warn == '确定':
            mcbShelf.clear()
            pymsgbox.alert('关键字已被清空！', 'guimcb.pyw')
        else:
            pymsgbox.alert('该操作已被用户取消。', 'guimcb.pyw')


    while 1:
        flag = pymsgbox.prompt('按1保存关键字\n按2加载关键字\n按3列出关键字\n'
                               '按4删除单个关键字\n按5删除所有关键字\n按取消退出\n请输入选项：',
                               '多重剪贴板功能表')
        if flag == '1':
            word = pymsgbox.prompt('请输入欲保存关键字：', '多重剪贴板功能表')
            if word is None:
                continue
            save_content(word)
        elif flag == '2':
            word = pymsgbox.prompt('请输入欲加载关键字：', '多重剪贴板功能表')
            if word is None:
                continue
            load_content(word)
        elif flag == '3':
            list_content()
        elif flag == '4':
            word = pymsgbox.prompt('请输入欲删除关键字：', '多重剪贴板功能表')
            if word is None:
                continue
            del_content(word)
        elif flag == '5':
            clear_all_content()
        elif flag is None:
            break
