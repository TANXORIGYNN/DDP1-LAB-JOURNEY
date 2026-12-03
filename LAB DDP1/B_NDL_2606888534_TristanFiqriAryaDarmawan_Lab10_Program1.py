def print_object(iterable_object):
    print(list(iterable_object))


class FibonacciSlice(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

    def __len__(self):               # 10 poin
        return max(0, self.end - self.start)

    def __iter__(self):              # 10 poin
        self.tempe_sekarang = 0
        self.tempe_berikutnya = 1
        for _ in range(self.start):
            self.tempe_sekarang, self.tempe_berikutnya = (
                self.tempe_berikutnya, self.tempe_sekarang + 
                self.tempe_berikutnya,
            )
        
        self.sisa = len(self)
        return self            
    

    def __next__(self):              # 30 poin
        if self.sisa <= 0:
            raise StopIteration
        hasil = self.tempe_sekarang
        self.tempe_sekarang, self.tempe_berikutnya = (
            self.tempe_berikutnya, self.tempe_sekarang + self.tempe_berikutnya, 
        )
        self.sisa -= 1
        return hasil

def main():

    # F_2=1, F_3=2, F_4=3, F_5=5, F_6=8, F_7=13

    my_fib_slice = FibonacciSlice(2, 8)
    print_object(my_fib_slice)       # [1, 2, 3, 5, 8, 13]
    print(len(my_fib_slice))         # 6


if __name__ == '__main__':
    main()

