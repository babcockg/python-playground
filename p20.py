class MySimpleClass:
    mydata = 'THIS IS THE DEFAULT FOR mydata'

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(mydata={self.mydata})"

def main():
    mic:MySimpleClass = MySimpleClass()
    print(mic)

if __name__ == "__main__":
    main()
