import { AfterViewInit, Component, effect, ElementRef, input, OnInit, ViewChild } from '@angular/core';
import { Edge, IdType, Network, Node, Options } from 'vis-network';
import { DataSet } from 'vis-data';
import { FullyConnectedModelEntity } from '../../../models/fully-connected-model-entity';

@Component({
  selector: 'app-visualize-fully-connected',
  templateUrl: './visualize-fully-connected.component.html',
  styleUrls: ['./visualize-fully-connected.component.css'],
  standalone: false
})
export class VisualizeFullyConnectedComponent implements OnInit, AfterViewInit {

  @ViewChild('networkContainer', { static: false }) networkContainer!: ElementRef;

  networkData = input<FullyConnectedModelEntity | undefined>();


  network:FullyConnectedModelEntity;
  networkInstance: Network;
  selectedEdges: Set<IdType> = new Set();
  inited: boolean = false;

  constructor(
  ) {
    effect(()=>{
      this.network = this.networkData() as FullyConnectedModelEntity;
      if(this.network != undefined && this.network?.layers?.length > 0 && this.inited){
        this.drawNetwork();
      }
    })
  }

  ngAfterViewInit() {
    this.inited = true;
    if(this.network != undefined){
      this.drawNetwork();
    }
  }


  ngOnInit() {
  }


  round(num: number): number {
    const value = Math.round(num * 100) / 100;
    return value;
  }


  private drawNetwork() {

    const layers = this.network.layers;
    const nodes = new DataSet<Node>();
    const edges = new DataSet<Edge>();

    const layerNeuronIds: string[][] = [];

    const neuronIds = Array.from({ length: layers[0].inputSize }, (_, i) => 'd' + i);
    layerNeuronIds.push(neuronIds);

    layers.forEach((layer, lIndex) => {
      const neuronIds = Array.from({ length: layer.outputSize }, (_, i) => lIndex+1 + ',' + i);
      layerNeuronIds.push(neuronIds);
    });

    layerNeuronIds[0].forEach((id) => {
      nodes.add({
        id,
        group: 'input',
        label: `${id}`,
        level: 0,
        shape: 'box',
        color: { background: 'white' },
        borderWidth: 0.1,
        font: {
          size: 15,
          color: '#000000',
        },
      });
    });
    layers.forEach((layer, layerIndex) => {
      layerNeuronIds[layerIndex+1].forEach((id) => {
        nodes.add({
          id, label: `${id}`,
          level: layerIndex+1,
          group: layer.activationFunction
        });
      });
    });

    layerNeuronIds[0].forEach((fromNeuron, fromIndex) => {
      layerNeuronIds[0 + 1].forEach((toNeuron, toIndex) => {
        let weight = 0;
        if(layers[0].weights != null && layers[0].weights.length > 0){
          weight = layers[0].weights[fromIndex][toIndex];
        }
        const edgeColor = weight === 0 ? 'black' : (weight < 0 ? 'red' : 'green');

        edges.add({
          id: `${fromNeuron}-${toNeuron}`,
          from: fromNeuron,
          to: toNeuron,
          value: this.round(weight),
          color: edgeColor,
        });
      });
    });

    layers.forEach((layer, layerIndex) => {
      if (layerIndex < layers.length - 1) {
        layerNeuronIds[layerIndex+1].forEach((fromNeuron, fromIndex) => {
          layerNeuronIds[layerIndex+1 + 1].forEach((toNeuron, toIndex) => {
            let weight = 0;
            if(layers[0].weights != null && layers[0].weights.length > 0){
              weight = layer.weights[fromIndex][toIndex];
            }
            const edgeColor = weight === 0 ? 'black' : (weight < 0 ? 'red' : 'green');

            edges.add({
              id: `${fromNeuron}-${toNeuron}`,
              from: fromNeuron,
              to: toNeuron,
              value: this.round(weight),
              color: edgeColor,
            });
          });
        });
      }
    });


    const options: Options = {
      layout: {
        hierarchical: {
          direction: 'LR',
          sortMethod: 'hubsize',
          levelSeparation: 200,
          nodeSpacing: 100,
          parentCentralization: false
        },
      },
      edges: {
        arrows: { to: false },
        color: { color: '#848484' },
        scaling: {
          min: 1,
          max: 1,
          label: {
            min: 15,
            max: 15
          }
        },
        font: {
          size: 5,
          color: '#000000',
          align: 'top',
        },
        hoverWidth: 2,
      },
      nodes: {
        size: 15,
        font: {
          size: 16,
          color: '#000000',
        },
      },
      physics: {
        enabled: true
      },
      interaction: {
        hover: true,
        hoverConnectedEdges: true
      }
    };

    const container = this.networkContainer.nativeElement;

    this.networkInstance = new Network(container, { nodes, edges }, options);

    this.addNetworkEventListeners(edges)
  }

  private addNetworkEventListeners(edges: DataSet<Edge>) {
    this.networkInstance.on('hoverEdge', (event) => this.onHoverEdge(event, edges));
    this.networkInstance.on('blurEdge', (event) => this.onBlurEdge(event, edges));
    this.networkInstance.on('hoverNode', (event) => this.onHoverNode(event, edges));
    this.networkInstance.on('blurNode', (event) => this.onBlurNode(event, edges));
    this.networkInstance.on('selectNode', (event) => this.onSelectNode(event, edges));
    this.networkInstance.on('deselectNode', (event) => this.onDeselectNode(event, edges));
    this.networkInstance.on('selectEdge', (event) => this.onSelectEdge(event, edges));
    this.networkInstance.on('deselectEdge', (event) => this.onDeselectEdge(event, edges));
  }

  private onHoverEdge(event: any, edges: DataSet<Edge>) {
    const edgeId = event.edge;
    const edge: Edge = edges.get(edgeId);
    edge.label = String(edge.value);
    edges.update(edge);
  }

  private onBlurEdge(event: any, edges: DataSet<Edge>) {
    const edgeId = event.edge;
    const edge: Edge = edges.get(edgeId);
    const selectedEdges = this.networkInstance.getSelectedEdges();
    if (!selectedEdges.includes(edge.id as IdType) && !this.selectedEdges.has(edge.id as IdType)) {
      edge.label = ' ';
      edges.update(edge);
    }
  }

  private onHoverNode(event: any, edges: DataSet<Edge>) {
    const nodeId = event.node;
    const connectedEdges = this.networkInstance.getConnectedEdges(nodeId);

    connectedEdges.forEach((edgeId: IdType) => {
      const edge = edges.get(edgeId);
      if (edge) {
        edge.label = String(edge.value);
        edges.update(edge);
      }
    });
  }

  private onBlurNode(event: any, edges: DataSet<Edge>) {
    const nodeId = event.node;
    const connectedEdges = this.networkInstance.getConnectedEdges(nodeId);

    connectedEdges.forEach((edgeId: IdType) => {
      const edge = edges.get(edgeId);
      const selectedEdges = this.networkInstance.getSelectedEdges();
      if (edge && !selectedEdges.includes(edge.id) && !this.selectedEdges.has(edge.id)) {
        edge.label = ' ';
        edges.update(edge);
      }
    });
  }

  private onSelectNode(event: any, edges: DataSet<Edge>) {
    const nodeId = event.nodes[0];
    const connectedEdges = this.networkInstance.getConnectedEdges(nodeId);
    connectedEdges.forEach((edgeId: IdType) => {
      const edge = edges.get(edgeId);
      if (edge) {
        edge.label = String(edge.value);
        edges.update(edge);
      }
    });
  }

  private onDeselectNode(event: any, edges: DataSet<Edge>) {
    const nodeId = event.previousSelection.nodes[0].id;
    const connectedEdges = this.networkInstance.getConnectedEdges(nodeId);
    connectedEdges.forEach((edgeId: IdType) => {
      const edge = edges.get(edgeId);
      if (edge) {
        edge.label = ' ';
        edges.update(edge);
      }
    });
  }

  private onSelectEdge(event: any, edges: DataSet<Edge>) {

    if(event.edges.length > 1){
      return;
    }
    const selectedEdgeIds = event.edges;
    selectedEdgeIds.forEach((edgeId: IdType) => {
      const edge = edges.get(edgeId);
      if (edge) {
        edge.label = String(edge.value);
        edges.update(edge);
        this.selectedEdges.add(edgeId);
      }
    });
  }

  private onDeselectEdge(event: any, edges: DataSet<Edge>) {
    const deselectedEdgeIds = event.edges;

    if (deselectedEdgeIds.length === 0) {
      this.selectedEdges.clear();
      edges.forEach((edge: Edge) => {
        edge.label = ' ';
        edges.update(edge);
      });

    } else {
      deselectedEdgeIds.forEach((edgeId: IdType) => {
        this.selectedEdges.delete(edgeId);
        const edge = edges.get(edgeId);
        if (edge) {
          edge.label = ' ';
          edges.update(edge);
        }
      });
    }
  }

}
