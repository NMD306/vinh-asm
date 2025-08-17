# Online Shop (OOP Assignment)

A minimal Online Shopping System implemented with Python OOP.

## How to run
```bash
python or py -m src.app.main
python or py -m src.app.cli (for user interactive interface)

### Error Handling
- `InvalidQuantityError` for non-positive quantities.
- `ProductNotInCartError` when removing a product that isn't present.
- Minimal validation in `User.__post_init__` (email must contain '@').
- CLI wraps add/remove in try/except and prints friendly messages.

