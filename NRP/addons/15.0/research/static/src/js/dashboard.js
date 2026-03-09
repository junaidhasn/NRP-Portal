/** @odoo-module */

import { registry } from "@web/core/registry"
import { KpiCard } from "./kpi_card"
import { ChartRenderer } from "./chart_renderer"
import { useService } from "@web/core/utils/hooks"
import { loadJS } from "@web/core/assets"
const { Component } = owl
const { onWillStart, useRef, useState } = owl.hooks;


export class OwlDashboard extends Component {
    
    setup(){
        
        this.state = useState({
            publications: {
                value:104,
                },
            projects: {
                value:104,
                },
            trainings: {
                value:104,
                },
            awards: {
                value:104,
                },
        })
        this.orm = useService("orm");

        onWillStart(async () => {
            await this.getPublications()
      });
        

    }
   
   async getPublications(){
//        let domain = [['state', 'in', ['approved', 'draft']]]
//        const data= await this.orm.call('research_publication','search_count',domain)
        const publication_count= await this.orm.call('research_publication','my_count',[[]])
        this.state.publications.value = publication_count
        const project_count= await this.orm.call('research_project','my_count',[[]])
        this.state.projects.value = project_count
        const training_count= (await this.orm.call('faculty_training','my_count',[[]]))
        this.state.trainings.value = training_count
        const award_count= (await this.orm.call('award_achievement','my_count',[[]]))
        this.state.awards.value = award_count


    }
}

OwlDashboard.template = "research.Dashboard"
OwlDashboard.components = {KpiCard, ChartRenderer}

registry.category('actions').add('research.dashboard_owl',OwlDashboard)