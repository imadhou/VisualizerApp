from marshmallow import Schema, fields, post_load

from app.dtos import DenseDTO

class DenseSchema(Schema):
    input_size = fields.Int(required=True, data_key="inputSize")
    output_size = fields.Int(required=True, data_key="outputSize")
    
    activation_function = fields.Str(required=False, default="sigmoid", data_key="activationFunction")
    is_last = fields.Bool(reqired=False, default=False, data_key="isLast")
    index = fields.Int(required=False, default=0)
    weights = fields.List(fields.List(fields.Float()), required=False, default=[])
    biases = fields.List(fields.Float(), required=False, default=[])
    
    @post_load
    def returnDTO(self, data, **kwargs):
        data['weights'] = data.get('weights', [])
        data['biases'] = data.get('biases', [])
        data['is_last'] = data.get('is_last', False)
        data['index'] = data.get('index', 0)
        return DenseDTO(**data)