# @class
# @description 
class NumericUtils:

    # @class
    # @description 
    # @param value any 
    # @return str 
    @staticmethod
    def to_price_format(value:any) -> str:
        try:
            return f"{float(value):.2f}"
        except:
            return "0.00"