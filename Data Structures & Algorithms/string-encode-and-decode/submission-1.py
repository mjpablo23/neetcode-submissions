class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""

        for index,s in enumerate(strs):
            str_len = str(len(s))
            if len(s) < 10:
                str_len = '00' + str_len
            elif len(s) < 100:
                str_len = '0' + str_len
            out += "#" + str_len + s
        print("out: " + out)
        return out

    def decode(self, s: str) -> List[str]:
        arr=[]
        i=0
        while i < len(s):
            c=s[i]
            if c == '#':
                i += 1
                str_len = ''
                dig_len = 0
                while dig_len < 3:
                    str_len += s[i]
                    dig_len += 1
                    i += 1
                str_len_val = int(str_len)
                print('str_len_val: ' + str(str_len_val), ', str_len: ' + str_len)

                word = ''
                j=0
                while j < str_len_val:
                    word += s[i+j]
                    j += 1
                i+=str_len_val
                arr.append(word)
        return arr