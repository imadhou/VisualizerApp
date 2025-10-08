import { Component, OnInit, output, signal } from '@angular/core';
import { FormBuilder, FormGroup, FormArray, Validators } from '@angular/forms';
import { FullyConnectedModelEntity } from '../../../models/fully-connected-model-entity';
import { DenseLayerEntity } from '../../../models/dense-layer-entity';

@Component({
  standalone: false,
  selector: 'app-create-fully-connected',
  templateUrl: './create-fully-connected.component.html',
  styleUrls: ['./create-fully-connected.component.scss']
})
export class CreateFullyConnectedComponent implements OnInit {

  onFormChanges = output<FullyConnectedModelEntity>();

  form: FormGroup;
  activationFunctions = ['ReLU', 'Sigmoid', 'Tanh', 'Leaky ReLU'];
  lossFunctions = ['MSE', 'CrossEntropy', 'BinaryCrossEntropy'];
  deleteEnabled: boolean;

  constructor(private fb: FormBuilder) {    }

  ngOnInit() {
    this.initForm();
  }

  initForm(){
    this.form = this.fb.group({
      inputSize: [4, [Validators.required, Validators.min(1)]],
      hiddenLayers: this.fb.array([
        this.fb.group({
          outputSize: [4, [Validators.required, Validators.min(1)]],
          activationFunction: ['Sigmoid', Validators.required]
        })
      ]),
      lossFunction: ['MSE', Validators.required]
    });
    this.emitFormChange();
    this.listenToFormChanges();
  }


  listenToFormChanges(){
    this.form.valueChanges.subscribe(v => {
      if(this.form.valid){
        this.emitFormChange();
      }
    })
  }

  emitFormChange(){
    const formValues = this.getValueFromForm();
    this.onFormChanges.emit(formValues);
  }

  getValueFromForm(): FullyConnectedModelEntity{
    const { inputSize, hiddenLayers, lossFunction } = this.form.value;
    const model = new FullyConnectedModelEntity({lossFunction: lossFunction});
    model.inputSize = inputSize;
    let last_output = 0;
    model.layers = hiddenLayers.map(({ outputSize, activationFunction }: DenseLayerEntity, index: number) => {
      const layer = {
        inputSize: index === 0 ? inputSize : last_output,
        outputSize: outputSize,
        activationFunction: activationFunction
      }
      last_output = outputSize
      return layer;
    });
    model.lossFunction = lossFunction;
    return model;
  }


  get hiddenLayers(): FormArray {
    return this.form.get('hiddenLayers') as FormArray;
  }

  addHiddenLayer(): void {
    const layer = this.fb.group({
      outputSize: [4, [Validators.required, Validators.min(1)]],
      activationFunction: ['Sigmoid', Validators.required]
    });
    this.hiddenLayers.push(layer);
    this.deleteEnabled = this.hiddenLayers.length > 1;
  }

  removeHiddenLayer(index: number): void {
    this.hiddenLayers.removeAt(index);
    this.deleteEnabled = this.hiddenLayers.length > 1;
  }


  onSubmit(event: Event): void {
    event.preventDefault();
    if (this.form.valid) {
      const model = this.getValueFromForm();
    }
  }

  get reversedLayers() {
    return this.hiddenLayers.controls.slice().reverse();
  }
}
