
class Solution(object):
    def isValid(self, s):

        a = []

        for i in s:

            if i == "(" or i == "[" or i == "{":
                a.append(i)

            elif i == ")" or i == "]" or i == "}":

                if not a:
                    return False

                top = a.pop()

                if i == ")" and top != "(":
                    return False

                if i == "]" and top != "[":
                    return False

                if i == "}" and top != "{":
                    return False

        return not a
