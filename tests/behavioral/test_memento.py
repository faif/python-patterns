import pytest

from patterns.behavioral.memento import NumObj, Transaction, memento


def test_object_creation():
    num_obj = NumObj(-1)
    assert repr(num_obj) == "<NumObj: -1>", "Object representation not as expected"


def test_rollback_on_transaction():
    num_obj = NumObj(-1)
    a_transaction = Transaction(True, num_obj)
    for _i in range(3):
        num_obj.increment()
    a_transaction.commit()
    assert num_obj.value == 2

    for _i in range(3):
        num_obj.increment()
    try:
        num_obj.value += "x"  # will fail
    except TypeError:
        a_transaction.rollback()
    assert num_obj.value == 2, "Transaction did not rollback as expected"


def test_rollback_with_transactional_annotation():
    num_obj = NumObj(2)
    with pytest.raises(TypeError):
        num_obj.do_stuff()
    assert num_obj.value == 2


def test_deep_memento_restore_preserves_snapshot_across_multiple_restores():
    class Bag:
        def __init__(self, items, meta):
            self.items = items
            self.meta = meta

    bag = Bag([1, 2], {"nested": ["a"]})
    restore = memento(bag, deep=True)

    bag.items.append(3)
    bag.meta["nested"].append("b")
    restore()
    assert bag.items == [1, 2]
    assert bag.meta == {"nested": ["a"]}

    bag.items.append(99)
    bag.meta["nested"].append("z")
    restore()
    assert bag.items == [1, 2]
    assert bag.meta == {"nested": ["a"]}


def test_transaction_deep_rollback_can_be_called_multiple_times():
    class Bag:
        def __init__(self, items):
            self.items = items

    bag = Bag([1, 2])
    transaction = Transaction(True, bag)

    bag.items.append(3)
    transaction.rollback()
    assert bag.items == [1, 2]

    bag.items.append(99)
    transaction.rollback()
    assert bag.items == [1, 2]


def test_shallow_memento_restore_handles_repeated_attribute_reassignment():
    class Holder:
        def __init__(self, items):
            self.items = items

    shared = [1, 2]
    holder = Holder(shared)
    restore = memento(holder, deep=False)

    holder.items = [3, 4]
    holder.extra = "temp"
    restore()
    assert holder.items is shared
    assert not hasattr(holder, "extra")

    holder.items = [5, 6]
    restore()
    assert holder.items is shared
