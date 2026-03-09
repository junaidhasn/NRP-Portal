/** @odoo-module */

import { registry } from "@web/core/registry"
import { loadJS } from "@web/core/assets"
const { Component } = owl
const { onWillStart, useState, useRef, onMounted } = owl.hooks;

export class ChartRenderer extends Component {
    setup(){
        this.chartRef = useRef("chart")
//        onWillStart(async ()=>{
//            await loadJS("https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.0/chart.umd.min.js")
//        })

        onMounted(()=>this.renderChart())
    }

    renderChart(){
        new Chart(this.chartRef.el,
        {
          type: this.props.type,
          data: {
            labels: [
                '2016',
                '2017',
                '2018',
                '2019',
                '2020',
                '2021',
                '2022',
                '2023'
              ],
              datasets: [
              {
                label: 'Conference',
                data: [75, 50, 89,65,86,50,102,110],
                hoverOffset: 4
              },{
                label: 'Journal',
                data: [45, 70, 35,49, 50, 43,76,89],
                hoverOffset: 4
              }]
          },
          options: {
            responsive: true,
            plugins: {
              legend: {
                position: 'bottom',
              },
              title: {
                display: true,
                text: this.props.title,
                position: 'bottom',
              }
            }
          },
        }
      );
    }
}

ChartRenderer.template = "research.ChartRenderer"
