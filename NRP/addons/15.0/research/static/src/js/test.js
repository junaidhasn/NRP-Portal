/** @odoo-module */

import { registry } from "@web/core/registry"
import { useService } from "@web/core/utils/hooks"
const { Component } = owl
const { onWillStart, useState } = owl.hooks;


export class OwlDashboard extends Component {
    setup(){
     }
}
OwlDashboard.template = "research.testDashboard"
registry.category('actions').add('research.test_dashboard_owl_js',OwlDashboard)