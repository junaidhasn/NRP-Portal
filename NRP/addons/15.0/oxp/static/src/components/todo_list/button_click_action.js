odoo.define('your_module_name.button_click_action', function(require) {
    'use strict';

    var core = require('web.core');
    var Widget = require('web.Widget');
    var rpc = require('web.rpc');

    var ButtonClickAction = Widget.extend({
        events: {
            'click .image-button': '_onButtonClick',
        },

        _onButtonClick: function() {
            // Trigger the action by its XML ID
            this.do_action('oxp.action_todo_list_js');
        },
    });

    core.action_registry.add('oxp.action_todo_list_js', ButtonClickAction);

    return ButtonClickAction;
});
