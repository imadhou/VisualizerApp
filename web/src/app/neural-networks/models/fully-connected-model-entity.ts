import { DenseLayerEntity } from "./dense-layer-entity";

export class FullyConnectedModelEntity{
  inputSize: number;
  layers: DenseLayerEntity[] = [];
  lossFunction: string = "";

  constructor(data: Partial<FullyConnectedModelEntity>) {
    Object.assign(this, data)
  }
}
