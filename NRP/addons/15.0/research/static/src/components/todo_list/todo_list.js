/** @odoo-module **/

import {registry} from '@web/core/registry';
const { Component,useState} = owl;
export class OwlTodoList extends Component{
    setup(){

    }
}
OwlTodoList.template = 'research.TodoList'

registry.category('actions').add('research.action_todo_js',OwlTodoList)


