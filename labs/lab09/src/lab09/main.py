import ast
import os


class FileStore:
    def __init__(self, path="info.txt"):
        self.path = path

    def load(self):
        """读取数据；文件不存在或为空时返回初始结构"""
        if not os.path.exists(self.path) or os.path.getsize(self.path) == 0:
            return {"手机号": [], "网址": []}
        with open(self.path, "r", encoding="utf-8") as f:
            content = f.read().strip()
        if not content:
            return {"手机号": [], "网址": []}
        # 用 literal_eval 替代 eval，只解析字面量，安全且兼容原 info.txt 格式
        return ast.literal_eval(content)

    def save(self, data):
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(str(data))

class AntiFraudSystem:
    """反诈查询 / 举报系统"""
    def __init__(self, store=None):
        self.store = store or FileStore()

    # ---------- 对外入口 ----------
    def run(self):
        print("1.反诈查询 2.举报 3.退出")
        while True:
            choice = input("请选择功能选项：").strip()
            if choice == "1":
                self.query()
            elif choice == "2":
                self.report()
            elif choice == "3":
                break
            else:
                print("无效选项，请重新选择")

    # ---------- 菜单 ----------
    def _choose_target(self, action):
        """action 为 '查询' 或 '举报'，返回 (类型, 数据)"""
        print(f"1.手机号{action} 2.网址{action}")
        sub = input("请输入选项：").strip()
        if sub == "1":
            return "手机号", input(f"请输入{action}的手机号：").strip()
        if sub == "2":
            return "网址", input(f"请输入{action}的网址：").strip()
        print("无效选项")
        return None, None

    def query(self):
        _type, data = self._choose_target("查询")
        if _type:
            self.search(_type, data, report=False)

    def report(self):
        _type, data = self._choose_target("举报")
        if _type:
            self.search(_type, data, report=True)

    # ---------- 核心业务 ----------
    def search(self, _type, data, report=False):
        data_store = self.store.load()
        records = data_store.setdefault(_type, [])
        index = self._find_index(records, data)

        if not report:                      # 查询
            if index is None:
                print("查询内容不存在")
            else:
                print(f"您查询的内容：{data},已被标记{records[index][data]}次.")
            return

        # 举报
        if index is None:
            records.append({data: 1})
        else:
            records[index][data] += 1
        self.store.save(data_store)
        print("举报成功")

    @staticmethod
    def _find_index(records, data):
        """返回 data 在 records 中所在字典的下标，找不到返回 None"""
        for i, item in enumerate(records):
            if data in item:
                return i
        return None


# 文件类型错误类
class FileTypeError(Exception):
    def __init__(self, err="仅支持BMP/PNG/JPEG格式"):
        super().__init__(err)

# 图片格式检测
class image_checker:

    SUPPORTED = {"jpg", "jpeg", "png", "bmp"}

    def __init__(self, file_name):
        self.file_name = file_name

    def _ext(self):
        if "." not in self.file_name:
            return ""
        return self.file_name.rsplit(".", 1)[1].lower()

    def upload(self):
        if self._ext() in self.SUPPORTED:
            print("上传成功")
        else:
            raise FileTypeError

    def run(self):
        try:
            self.upload()
        except FileTypeError as error:
            print(error)


def main() -> None:
    # file_name = input("请输入上传图片的名称（包含BMP/PNG/JPEG格式）：")
    # image_checker(file_name).run()
    AntiFraudSystem().run()



if __name__ == "__main__":
    main()