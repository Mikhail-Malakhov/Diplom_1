from praktikum.praktikum import main


class TestPraktikum:

    def test_main_prints_receipt(self, capsys):
        main()

        expected = (
            '(==== black bun ====)\n'
            '= sauce sour cream =\n'
            '= filling cutlet =\n'
            '= filling dinosaur =\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 700\n'
        )

        assert capsys.readouterr().out == expected
