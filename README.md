cat > README.md <<'EOF'
# geometric_lib — Лабораторная №2: Документирование

Библиотека для работы с площадью и периметром квадратов и кругов.

## Быстрый старт
```bash
python -m venv .venv
source .venv/bin/activate
python - <<'PY'
import geometric_lib.circle as circle, geometric_lib.square as square
print(circle.perimeter(10))  # 62.83185307179586
print(square.area(10))       # 100
PY
Доступные функции и примеры
circle.area(r) — площадь круга; пример: round(circle.area(2), 12) == 12.566370614359
circle.perimeter(r) — периметр круга; пример: round(circle.perimeter(0.5), 12) == 3.14159265359
square.area(a) — площадь квадрата; пример: square.area(10) == 100
square.perimeter(a) — периметр квадрата; пример: square.perimeter(20) == 80
Документация
API: docs/API.md
История изменений: CHANGELOG.md

---
Примечание: изменение для Pull Request (ЛР2).
