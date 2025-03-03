from . import models

# built in fields
    # id
    # create_date
    # create_uid
    # update_date
    # update_uid
    # Menu > Actions > Views
    # fields.Datetime.now
    # default for (boolean, integer, float, string)
    # reserved field default and Set the appropriate default value for the active field so it doesn’t disappear anymore.
#     Add state field.

# Add a state field to the estate.property model. Five values are possible: New, Offer Received, Offer Accepted, Sold and Cancelled. It must be required, should not be copied and should have its default value set to ‘New’.

# Make sure to use the correct type!
'''
Action can active with menu, button, context
Menu - Action - Model
Root menu -> Top bar menu -> Action menu

<menuitem id="test_menu_root" name="Test">
    <menuitem id="test_first_level_menu" name="First Level">
        <menuitem id="test_model_menu_action" action="test_model_action"/>
    </menuitem>
</menuitem>

some fields have a default value

some fields are read-only

some fields are not copied when duplicating the record
'''
# The object self.env gives access to request parameters and other useful things:

# self.env.cr or self._cr is the database cursor object; it is used for querying the database

# self.env.uid or self._uid is the current user’s database id

# self.env.user is the current user’s record

# self.env.context or self._context is the context dictionary

# self.env.ref(xml_id) returns the record corresponding to an XML id

# self.env[model_name] returns an instance of the given model
# One2many is virtual relationship
# public methods should return something because xml will call with rpc
# Must use float_compare and float_is_zero of odoo.tools.float_utils
# Prefer sql more than python
# readonly
# invisible
# required
# expr="field[@name='value']"
# position: inside, before, after, replace, attributes