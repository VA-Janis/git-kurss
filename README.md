# git-kurss
Programmatūras ieviešanas un uzturēšanas dzīves cikls un procesu automatizācija
Pirmā izmaiņa

## Kalkulators

Fails `practice.py` satur kalkulatora galveno funkciju. Tā ļauj izvēlēties saskaitīšanu vai reizināšanu, ievadīt veselus skaitļus un atkārtot aprēķinus. Atbalsta funkcijas (`add_numbers`, `multiply_numbers`, `read_integer`, `select_operation` un `ask_to_repeat`) atrodas failā `utils.py`. Nederīgas izvēles vai ievades gadījumā programma pieprasa ievadīt vērtību atkārtoti.

Lai palaistu kalkulatoru no projekta mapes:

```bash
python practice.py
```

Testi atrodas failā `test_practice.py` un pārbauda matemātiskās funkcijas, nederīgas ievades apstrādi, darbības izvēli un aprēķinu atkārtošanu. Lai palaistu testus:

```bash
python -m unittest -v test_practice
```

Koda kvalitātes pārbaudei izmanto Ruff:

```bash
python -m pip install ruff
python -m ruff check .
```

## Automātiskie testi

Failā `.github/workflows/tests.yml` ir GitHub Actions workflow, kas katra commit push uz jebkuru branch laikā uz Ubuntu runnera instalē Python, Ruff un palaiž Ruff pārbaudi ar `python -m ruff check .`, pēc tam vienību testus ar komandu `python -m unittest -v test_practice`.
