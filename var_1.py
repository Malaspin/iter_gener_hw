class FlatIterator:

    def __init__(self, list_of_list):
        self.lists = list_of_list
        self.list_ind = 0
        self.iter_ind = 0


    def __iter__(self):
        return self

    def __next__(self):
        if self.list_ind >= len(self.lists):
            raise StopIteration
        if self.iter_ind >= len(self.lists[self.list_ind]):
            self.iter_ind = 0
            self.list_ind += 1
            if self.list_ind >= len(self.lists):
                raise StopIteration
            item = self.lists[self.list_ind][self.iter_ind]
            self.iter_ind += 1
            return item
        else:
            item =  self.lists[self.list_ind][self.iter_ind]
            self.iter_ind += 1
            return item


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
