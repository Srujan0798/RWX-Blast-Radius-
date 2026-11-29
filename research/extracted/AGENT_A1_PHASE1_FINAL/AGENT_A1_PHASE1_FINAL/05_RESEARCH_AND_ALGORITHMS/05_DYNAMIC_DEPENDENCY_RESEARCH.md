# Research Area C — Dynamic Dependency Analysis (`BIB-05`)

- **[Ekstazi (Gligoric et al., 2015)](https://www.researchgate.net/publication/308869790_Ekstazi_Lightweight_Test_Selection):** Tracks dynamic file dependencies per test in Java/JUnit with low overhead.
- **Python Transferability:** `EkstaP` in `NameRTS` (`BIB-01`) showed `100%` safety on Python, but only `7.42%` test reduction (`3.10%` time reduction) due to eager importing.
- **RWX Role:** Dynamic dependency / `coverage.py` file maps built on `eb11aec` serve as our **conservative safety floor** when static AST resolution hits dynamic dispatch or `__init__.py`.
