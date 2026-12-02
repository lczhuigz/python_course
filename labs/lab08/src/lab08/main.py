import os
import random

# 自定义列表
class MyList:
    def __isnumber(self, n):
        if not isinstance(n, (int, float, complex)):
            return False
        return True
    # 构造函数，进行必要的初始化
    def __init__(self, *args):
        for arg in args:
            if not self.__isnumber(arg):
                print('所有的元素必须是数字类型')
                return
        self.__value = list(args)
    def __str__(self):
        return str(self.__value)
    def __del__(self):
        del self.__value
    # 重载运算符+
    def __add__(self, num):
        if self.__isnumber(num):
            # 数组中所有元素都与数字num相加
            my_list = MyList()
            my_list.__value = [elem + num for elem in self.__value]
            return my_list
    # 重载运算符-
    # 数组中每个元素都与数字num相减，返回新数组
    def __sub__(self, num):
        if not self.__isnumber(num):
            print('所有的元素必须是数字类型')
            return
        my_list = MyList()
        my_list.__value = [elem - num for elem in self.__value]
        return my_list
    # 重载运算符*
    # 数组中每个元素都与数字num相乘，返回新数组
    def __mul__(self, num):
        if not self.__isnumber(num):
            print('所有的元素必须是数字类型')
            return
        my_list = MyList()
        my_list.__value = [elem * num for elem in self.__value]
        return my_list
    # 重载运算符/
    # 数组中每个元素都与数字num相除，返回新数组
    def __truediv__(self, num):
        if not self.__isnumber(num):
            print('所有的元素必须是数字类型')
            return
        my_list = MyList()
        my_list.__value = [elem / num for elem in self.__value]
        return my_list


# 人机猜拳游戏
class Player:
    def __init__(self):
        self.dict_gesture = {0: '剪刀', 1: '石头', 2: '布'}

    def gesture(self, num):
        return self.dict_gesture[num]


class AIPlayer(Player):
    play_data = []  # 存储玩家猜拳手势

    def ai_gesture(self):
        while True:
            computer = random.randint(0, 2)
            if len(self.play_data) >= 4:
                # 获取玩家出拳的最大概率
                max_prob = max(self.play_data, key=self.play_data.count)
                if max_prob == '剪刀':
                    return '石头'
                elif max_prob == '石头':
                    return '布'
                else:
                    return '剪刀'
            else:
                return self.dict_gesture[computer]


class Game(Player):
    def game_judge(self):
        player_num = int(input("请输入(0剪刀、1石头、2布:)"))  # 玩家输入的手势
        player = self.gesture(player_num)
        AIPlayer().play_data.append(player)
        ai_player = AIPlayer().ai_gesture()
        if (player == '剪刀' and ai_player == '布') or \
                (player == '石头' and ai_player == '剪刀') \
                or (player == '布' and ai_player == '石头'):
            print(f"电脑出的手势是{ai_player},恭喜，你赢了!")
        elif (player == '剪刀' and ai_player == '剪刀') or \
                (player == '石头' and ai_player == '石头') \
                or (player == '布' and ai_player == '布'):
            print(f"电脑出的手势是{ai_player},打成平局了！")
        else:
            print(f"电脑出的手势是{ai_player},你输了，再接再厉！")

    def run(self):
        self.game_judge()
        while True:
            option = input("是否继续:y/n\n")
            if option == 'y':
                self.game_judge()
            else:
                break


# 生词本
class WordBook:
    def __init__(self, filename):
        self.filename = filename  # 文件名
        self.words = []  # 单词列表，用于保存所有的单词及其翻译
        self.load_words()  # 从文件中加载所有的单词

    # 加载单词
    def load_words(self):
        # 判断当前目录下是否存在指定的文件
        if os.path.exists(self.filename) is not True:  # 不存在
            load_mode = 'w+'  # 指定打开文件的模式，该模式下会在没有文件时创建新文件
        else:  # 存在
            load_mode = 'r+'  # 指定打开文件的模式，该模式下会在有文件时保留原有内容
        with open(self.filename, load_mode, encoding='utf-8') as f:
            # 逐行读取文件中的内容
            all_data = f.readlines()
            for line_data in all_data:
                info_dict = dict()
                # 将每行内容转换为字典，字典的键为单词，值为翻译
                step_one = line_data.replace('{', '').replace('}', '')
                step_two = step_one.split(':')
                en = step_two[0].split(',')[0].replace("'", '').strip()
                zh = step_two[1].split(',')[0].replace("'", '').strip()
                info_dict[en] = zh
                # 将字典保存到列表中
                self.words.append(info_dict)

    # 保存单词
    def save_words(self):
        # 以w+模式打开指定文件，如果文件已经存在，则会清空文件的内容
        with open(self.filename, 'w+', encoding='utf-8') as f:
            # 将单词列表中的字典逐个写入文件中
            f.writelines(str(word) + '\n' for word in self.words)

    # 查看单词
    def view_words(self):
        if len(self.words) == 0:
            print('生词本内容为空')
        else:
            for word_tra in self.words:
                print(f'{word_tra}')

    # 背单词
    def memorize_word(self):
        if not self.words:
            print('生词本内容为空')
            return

        # 所有英文单词
        en_li = []
        for i in self.words:
            for j in i.keys():
                en_li.append(j)
        # 随机产生的英语单词
        for random_word in set(en_li):
            # 获取该单词在en_li中的索引
            random_word_index = en_li.index(random_word)
            # 获取该单词所对应的中文
            words_zh = self.words[random_word_index][random_word]
            in_words = input("请输入" + random_word + '翻译' + '：\n')
            # 判断翻译是否正确
            if in_words == words_zh:
                print('太棒了')
            else:
                print('再想想')

    # 添加新单词
    def add_word(self):
        word = input('请输入新单词：').strip()
        if word not in self.words:
            translate = input('请输入单词翻译：')
            word_dict = {word: translate}
            self.words.append(word_dict)
            print('添加成功')
        else:
            print('添加的单词已存在')

    # 删除单词
    def delete_word(self):
        if len(self.words) == 0:
            print("生词本内容为空")
        else:
            # 所有英文单词
            en_li = []
            for i in self.words:
                for j in i.keys():
                    en_li.append(j)
            del_words = input("请输入要删除的单词：\n")
            if del_words not in en_li:
                print('删除的单词不存在')
            else:
                # 获取要删除单词的索引
                del_words_index = en_li.index(del_words)
                # 删除单词
                self.words.pop(del_words_index)
                print('单词删除成功')

    # 清空生词本
    def clear_words(self):
        self.words.clear()
        print('清空成功')
        print(self.words)

    def show_menu(self):
        print('=' * 20)
        print('1.查看单词')
        print('2.背单词')
        print('3.添加新单词')
        print('4.删除单词')
        print('5.清空生词本')
        print('6.退出')
        print('=' * 20)

    def run(self):
        print('欢迎使用生词本！')
        while True:
            self.show_menu()
            choice = input('请输入功能选项: ')
            if choice == '1':
                self.view_words()  # 查看单词
            elif choice == '2':
                self.memorize_word()  # 背单词
            elif choice == '3':  # 添加新单词
                self.add_word()
            elif choice == '4':  # 删除单词
                self.delete_word()
            elif choice == '5':  # 清空生词本
                self.clear_words()
            elif choice == '6':  # 退出
                self.save_words()
                print('再见!')
                break
            else:
                print('无效选项')

# 航天器信息查询工具
class Search:
    info =  [{'天问一号': {'时间': '2020年', '简介': '天问一号是我国自行研制的'
            '探测器，负责执行我国第一次自主火星探测任务。'}},
    {'长征十一号海射运载火箭': {'时间': '2015年','简介': '长征十一号运载'
    '火箭是我国自主研制的一型四级全固体运载火箭， 主要用于快速机动发射应急卫星，'
    '满足自然灾害、突发事件等应急悄况下微小卫星发射需求。'}},
   {'长征五号B运载火箭': {'时间': '2020年','简介': '长征五号B运载火箭是'
    '专门为我国载人航天工程空间站建设而研制的一型新型运载火箭， 以长征五号火箭为基础'
    '改进而成，是我国近地轨道运载能力最大的新一代运载火箭。'}}]
    def search_info(self):
        name_li = []          # 存储航天器和火箭的名称
        print('✈' * 11)
        # 输出所有名称
        for info_dict in self.info:
            for name in info_dict:
                name_li.append(name)
                print(name)
        print('✈' * 11)
        search_name = input('请输入查询名称：')
        if search_name not in name_li:         # 判断查询的名称是否存在
            print('查询的名称不存在')
        else:
            for i in Search.info:
                for s_name, s_info, in i.items():
                    if s_name == search_name:       # 判断查询的名称是否存在
                        for title, info in s_info.items():
                            print(title + ':' + info)


def main() -> None:
    # search = Search()
    # search.search_info()
    # word_book = WordBook('words.txt')
    # word_book.run()
    # game = Game()
    # game.run()
    add_demo = MyList(1, 2, 3, 4, 5)
    print(add_demo + 1)
    print(add_demo - 1)
    print(add_demo * 2)
    print(add_demo / 2)



if __name__ == "__main__":
    main()