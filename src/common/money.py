from decimal import getcontext

# Central place to tweak money precision if needed
getcontext().prec = 28
