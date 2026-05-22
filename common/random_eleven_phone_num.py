import random


class randomElevenPhoneNum:

    # 产生11位随机手机号码
    @classmethod
    def generate_phone_number(cls):
        phone_number = '1'  # 手机号码以1开头

        for _ in range(10):
            digit = random.randint(0, 9)  # 生成0到9之间的随机数字
            phone_number += str(digit)
        return phone_number
