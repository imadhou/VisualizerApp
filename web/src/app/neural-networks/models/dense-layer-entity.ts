export class DenseLayerEntity{
  inputSize: number;
  outputSize: number;
  activationFunction: string;
  isLast: boolean;
  index: number;
  weights: [];
  biases: [];

  constructor(inputSize: number, outputSize: number, activationFunction: string, isLast: boolean) {
    this.inputSize = inputSize;
    this.outputSize = outputSize;
    this.activationFunction = activationFunction;
    this.isLast = isLast;
  }
}
