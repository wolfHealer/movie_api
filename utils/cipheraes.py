import Crypto.Cipher.AES
import Crypto.Random
import base64
import binascii
import json
import hmac



class Cipher_AES:
    pad_default = lambda x, y: x + (y - len(x) % y) * " ".encode("utf-8")
    unpad_default = lambda x: x.rstrip()
    pad_user_defined = lambda x, y, z: x + (y - len(x) % y) * z.encode("utf-8")
    unpad_user_defined = lambda x, z: x.rstrip(z)
    pad_pkcs5 = lambda x, y: x + (y - len(x) % y) * chr(y - len(x) % y).encode("utf-8")
    unpad_pkcs5 = lambda x: x[:-ord(x[-1])]

    def __init__(self, key="abcdefgh12345678", iv=Crypto.Random.new().read(Crypto.Cipher.AES.block_size)):
        self.__key = key
        self.__iv = iv

    def set_key(self, key):
        self.__key = key

    def get_key(self):
        return self.__key

    def set_iv(self, iv):
        self.__iv = iv

    def get_iv(self):
        return self.__iv

    def Cipher_MODE_ECB(self):
        self.__x = Crypto.Cipher.AES.new(self.__key.encode("utf-8"), Crypto.Cipher.AES.MODE_ECB)

    def Cipher_MODE_CBC(self):
        self.__x = Crypto.Cipher.AES.new(self.__key.encode("utf-8"), Crypto.Cipher.AES.MODE_CBC,
                                         self.__iv.encode("utf-8"))

    def encrypt(self, text, cipher_method, pad_method="", code_method=""):
        if cipher_method.upper() == "MODE_ECB":
            self.Cipher_MODE_ECB()
        elif cipher_method.upper() == "MODE_CBC":
            self.Cipher_MODE_CBC()

        # 首先对整个文本进行填充
        padded_text = self.pad_method(text.encode("utf-8"), pad_method)

        # 然后一次性加密整个填充后的文本
        cipher_text = self.__x.encrypt(padded_text)

        if code_method.lower() == "base64":
            return base64.b64encode(cipher_text).decode("utf-8").rstrip()
        elif code_method.lower() == "hex":
            return binascii.b2a_hex(cipher_text).decode("utf-8").rstrip()
        else:
            return cipher_text

    def pad_method(self, text, method):
        block_size = Crypto.Cipher.AES.block_size  # 通常是 16
        if method == "":
            return Cipher_AES.pad_default(text, block_size)
        elif method == "PKCS5Padding":
            return Cipher_AES.pad_pkcs5(text, block_size)
        else:
            return Cipher_AES.pad_user_defined(text, block_size, method)

    def decrypt(self, cipher_text, cipher_method, pad_method="", code_method=""):
        if cipher_method.upper() == "MODE_ECB":
            self.Cipher_MODE_ECB()
        elif cipher_method.upper() == "MODE_CBC":
            self.Cipher_MODE_CBC()

        if code_method.lower() == "base64":
            cipher_text = base64.b64decode(cipher_text)
        elif code_method.lower() == "hex":
            cipher_text = binascii.a2b_hex(cipher_text)
        else:
            cipher_text = cipher_text.encode("utf-8")

        decrypted_text = self.__x.decrypt(cipher_text)
        return self.unpad_method(decrypted_text.decode("utf-8", errors="ignore"), pad_method)

    def text_verify(self, text, method):
        while len(text) > len(self.__key):
            text_slice = text[:len(self.__key)]
            text = text[len(self.__key):]
            yield text_slice
        else:
            if len(text) == len(self.__key):
                yield text
            else:
                yield self.pad_method(text, method)

    def unpad_method(self, text, method):
        if method == "":
            return Cipher_AES.unpad_default(text)
        elif method == "PKCS5Padding":
            return Cipher_AES.unpad_pkcs5(text)
        else:
            return Cipher_AES.unpad_user_defined(text, method)


# 需要提交的data数据加密
def data_encode(data: dict, request_operator_info: dict):
    cipher_method = "MODE_CBC"
    pad_method = "PKCS5Padding"
    code_method = "base64"
    try:
        datastr = json.dumps(data)
        cipher = Cipher_AES(key=request_operator_info.get("DataSecret"), iv=request_operator_info.get("DataSecretIV"))
        # 加密输入参数
        return cipher.encrypt(
            text=datastr,
            cipher_method=cipher_method,
            pad_method=pad_method,
            code_method=code_method
        ).replace('\n', '').replace('\r', '')
    except Exception as e:
        return None


# 获取的响应data数据用供应商key解密
def data_decode(response_encode_data: str, request_operator_info: dict):
    cipher_method = "MODE_CBC"
    pad_method = "PKCS5Padding"
    code_method = "base64"
    try:
        # evc_logger.info("response_encode_data:",response_encode_data)
        de_str = Cipher_AES(
            request_operator_info.get("DataSecret"),
            request_operator_info.get("DataSecretIV")).decrypt(response_encode_data, cipher_method, pad_method,
                                                               code_method)
        # evc_logger.info("解密data数据:", de_str)
        return json.loads(de_str)
    except Exception as e:
        return None


def hmac_md5(key, s):
    return hmac.new(key.encode("utf-8"), s.encode("utf-8"), 'MD5').hexdigest()


if __name__ == '__main__':
    key = "1234567890abcdef"
    iv = "1234567890abcdef"

    # msg = {"OperatorID":"test12345","OperatorSecret":"aaaa123456"}
    # msg = json.dumps(msg)
    # or #
    msg = '''
{
    "OperatorID":"test12345",
    "OperatorSecret":"aaaa123456"
}
'''

    cipher_method = "MODE_CBC"
    pad_method = "PKCS5Padding"
    code_method = "base64"

    cipher_text = Cipher_AES(key, iv).encrypt(msg, cipher_method, pad_method, code_method)
    cipher_text = cipher_text.replace('\n', '')

    # evc_logger.info(type(cipher_text))
    text = Cipher_AES(key, iv).decrypt(cipher_text, cipher_method, pad_method, code_method)

    # 解密其他平台demo
    sc = "rTXpsYeRfzJjGj0rYgB7TFd683d6nx5BtkQd7rt5nnY6v2kkQuvlBIQI5J3+8ed51ipZO2pnX0jWI4HVMrRyY4iJqgja7tfkyGkCfplamk0="
    text2 = Cipher_AES(key, iv).decrypt(sc, cipher_method, pad_method, code_method)
