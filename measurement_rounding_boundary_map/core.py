
from decimal import Decimal, ROUND_HALF_EVEN, localcontext

def run(data):
    def parse(v):
        if not isinstance(v,str) or len(v)>30:
            raise ValueError("decimal string")
        try:
            number=Decimal(v)
        except ArithmeticError as error:
            raise ValueError("decimal string") from error
        if not number.is_finite() or abs(number)>10**12 or number.as_tuple().exponent < -12:
            raise ValueError("decimal limits")
        return number
    lower,upper,quantum=(parse(data[k]) for k in ("lower","upper","display_unit"))
    if upper<lower or quantum<=0 or quantum.normalize().as_tuple().digits!=(1,):
        raise ValueError("bounds or display unit")
    samples=data["samples"]
    if not isinstance(samples,list) or len(samples)>10000:
        raise ValueError("samples")
    changes=[]
    with localcontext() as context:
        context.prec=40
        for index,stored in enumerate(samples):
            value=parse(stored)
            display=value.quantize(quantum.normalize(), rounding=ROUND_HALF_EVEN)
            actual=lower<=value<=upper
            displayed=lower<=display<=upper
            if actual!=displayed:
                changes.append(dict(index=index,rounded=str(display),raw_accepts=actual,display_accepts=displayed))
    return {"changes":changes}
