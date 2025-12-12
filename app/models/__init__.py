from .transactions import *
from .customer_plan import *
from .invoice import *
from .plan import *
from .customers import *

# Pydantic v2 requires models with forward references to be rebuilt after
# all referenced types are defined. Calling `model_rebuild()` when
# available resolves forward refs and avoids the "not fully defined"
# TypeAdapter error when FastAPI inspects request bodies.
for _name in ("Invoice", "Customer", "Transaction", "Plan"):
	_cls = globals().get(_name)
	if _cls is not None and hasattr(_cls, "model_rebuild"):
		try:
			_cls.model_rebuild()
		except Exception:
			# If rebuild fails, we silently continue — the original
			# error message will appear when the endpoint is hit.
			pass