from src.tools.array_tools import dict_to_json_str
from src.tools.strdata.jsonmanager import JsonManager

# @class Actor
# @description It collect the data related to be manage in the testing.
class Actor:

    # @method __init__
    # @description Default constructor
    def __init__( self ):
        self._attrs = JsonManager()

    # @method set_attributes
    # @description It specify the new group of attributes assigned to the actor,
    #              if the attributes param is null then a empty JsonManager is
    #              assigned.
    # @param attributes JsonManager It is the group of new parameters.
    def set_attributes( self, attributes: JsonManager ):
        if( attributes is None ):
            self._attrs = JsonManager()
            return
        self._attrs = attributes
        
    # @method get_attributes
    # @description It return al attrubtes of the actor.
    # @return JSonManager It is the group= of attributes of the actor.
    def get_attributes(self) -> JsonManager:
        return self._attrs
        
    # @method get
    # @description It return the value of a spcific path, if the attributes not exists then return None.
    # @param path string It is the 
    def get( self, attr ) -> any:
        return self._attrs.get( attr)

    # @method set
    # @description It specify a value for an attribute, if the attribute not exist then 
    # the attribute is created with the new value
    # @param path string It is the path of the atribute if the attribute does not exist then 
    # the attribute is created with the value.
    # @param path string It is the path pof the attribute
    # @param value any It is the value assigned to the attribute.
    def set( self, attr, value):
        self._attrs.set( attr, value)

    # @method remove
    # @description It remove an attribute of the collection/
    # @param path string It thje path of the attribute.
    def remove( self, attr ):
        self._attrs.remove( attr)

    # @method exists
    # @description It verify if an atribute exists.
    # @param path string It is the path of the attributed'
    # @return bool It return true if the attibute exists,
    def exists( self, attr ) -> bool:
        return self._attrs.exists( attr)

    # @method clone
    # @description It return a new version of the actor.
    # @return Actor It is the neew actor with the same data of the current actor.
    def clone( self ):
        raise Exception( "The clone() method should be implemented.")

    # @method to_json
    # @description It return the attributes and value in a json format,
    def to_json( self ) -> any:
        self._attrs.set("class_type",self.__class__.__name__)
        return self._attrs.to_json()
    
    # @method to_str
    # @description Converts the to_json() result into a formatted JSON string.
    # @return string JSON representation.
    def to_str(self) -> str :
        return dict_to_json_str(self.to_json())

