from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, DateField, SubmitField
from wtforms.validators import DataRequired, NumberRange


class GardenForm(FlaskForm):
    width = IntegerField('Largeur (m)', validators=[DataRequired(), NumberRange(min=1)])
    height = IntegerField('Hauteur (m)', validators=[DataRequired(), NumberRange(min=1)])
    sunlight = SelectField('Ensoleillement',
                           choices=[('plein soleil', 'Plein soleil'),
                                    ('mixtes', 'Mixtes'),
                                    ('ombre partielle', 'Ombre partielle')],
                           validators=[DataRequired()])
    submit = SubmitField('Enregistrer')


class ZoneForm(FlaskForm):
    name = StringField('Nom de la zone', validators=[DataRequired()])
    x = IntegerField('Coordonnée X (m)', validators=[DataRequired(), NumberRange(min=0)])
    y = IntegerField('Coordonnée Y (m)', validators=[DataRequired(), NumberRange(min=0)])
    w = IntegerField('Largeur (m)', validators=[DataRequired(), NumberRange(min=1)])
    h = IntegerField('Hauteur (m)', validators=[DataRequired(), NumberRange(min=1)])
    submit = SubmitField('Enregistrer')


class PlantForm(FlaskForm):
    name = StringField('Nom de la plante', validators=[DataRequired()])
    required_sunlight = SelectField('Ensoleillement requis',
                                    choices=[('plein soleil', 'Plein soleil'),
                                             ('mixtes', 'Mixtes'),
                                             ('ombre partielle', 'Ombre partielle')],
                                    validators=[DataRequired()])
    water_needs = SelectField('Besoins en eau',
                              choices=[('faible', 'Faible'), ('modéré', 'Modéré'), ('abondant', 'Abondant')],
                              validators=[DataRequired()])
    growth_days = IntegerField('Durée de croissance (jours)', validators=[DataRequired(), NumberRange(min=1)])
    stage = SelectField('Stade actuel',
                        choices=[('germination', 'Germination'), ('croissance', 'Croissance'),
                                 ('maturité', 'Maturité')],
                        validators=[DataRequired()])
    planted_at = DateField('Date de plantation', format='%Y-%m-%d')
    submit = SubmitField('Enregistrer')
