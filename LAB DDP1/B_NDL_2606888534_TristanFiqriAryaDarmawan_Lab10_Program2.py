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
        telur_dadar = 0
        while telur_dadar < self.start:
            es_teh = self.tempe_sekarang + self.tempe_berikutnya
            self.tempe_sekarang = self.tempe_berikutnya
            self.tempe_berikutnya = es_teh
            telur_dadar = telur_dadar + 1
            
        while telur_dadar < self.end:
            yield self.tempe_sekarang
            
            es_teh = self.tempe_sekarang + self.tempe_berikutnya
            self.tempe_sekarang = self.tempe_berikutnya
            self.tempe_berikutnya = es_teh
            telur_dadar = telur_dadar + 1
    
def main():

    # F_2=1, F_3=2, F_4=3, F_5=5, F_6=8, F_7=13

    my_fib_slice = FibonacciSlice(2, 8)
    print_object(my_fib_slice)       # [1, 2, 3, 5, 8, 13]
    print(len(my_fib_slice))         # 6


if __name__ == '__main__':
    main()