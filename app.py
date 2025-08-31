from flask import Flask, render_template, redirect, url_for, flash, request
from config import Config
from models import db, Garden, Zone, Plant
from forms import GardenForm, ZoneForm, PlantForm
from flask_migrate import Migrate

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
migrate = Migrate(app, db)


# --------------------------------------------------------------
# Helper : récupérer le jardin unique (ou en créer un par défaut)
# --------------------------------------------------------------
def get_garden():
    garden = Garden.query.first()
    if not garden:
        garden = Garden(width=10, height=6, sunlight='mixtes')
        db.session.add(garden)
        db.session.commit()
    return garden


# --------------------------- ROUTES ---------------------------
@app.route('/', methods=['GET', 'POST'])
def index():
    garden = get_garden()
    form = GardenForm(obj=garden)
    if form.validate_on_submit():
        garden.width = form.width.data
        garden.height = form.height.data
        garden.sunlight = form.sunlight.data
        db.session.commit()
        flash('Paramètres du jardin mis à jour.', 'success')
        return redirect(url_for('index'))
    return render_template('index.html', garden=garden, form=form)


@app.route('/zones')
def zones():
    garden = get_garden()
    return render_template('zones.html', garden=garden)


@app.route('/zone/add', methods=['GET', 'POST'])
def zone_add():
    garden = get_garden()
    form = ZoneForm()
    if form.validate_on_submit():
        # Vérifier que la zone reste dans le jardin
        if (form.x.data + form.w.data > garden.width) or (form.y.data + form.h.data > garden.height):
            flash('La zone dépasse les limites du jardin.', 'danger')
        else:
            zone = Zone(name=form.name.data,
                        x=form.x.data, y=form.y.data,
                        w=form.w.data, h=form.h.data,
                        garden=garden)
            db.session.add(zone)
            db.session.commit()
            flash('Zone créée.', 'success')
            return redirect(url_for('zones'))
    return render_template('zone_form.html', form=form, action='Ajouter')


@app.route('/zone/<int:zone_id>/edit', methods=['GET', 'POST'])
def zone_edit(zone_id):
    garden = get_garden()
    zone = Zone.query.get_or_404(zone_id)
    form = ZoneForm(obj=zone)
    if form.validate_on_submit():
        if (form.x.data + form.w.data > garden.width) or (form.y.data + form.h.data > garden.height):
            flash('La zone dépasse les limites du jardin.', 'danger')
        else:
            zone.name = form.name.data
            zone.x = form.x.data
            zone.y = form.y.data
            zone.w = form.w.data
            zone.h = form.h.data
            db.session.commit()
            flash('Zone mise à jour.', 'success')
            return redirect(url_for('zones'))
    return render_template('zone_form.html', form=form, action='Modifier')


@app.route('/zone/<int:zone_id>/delete', methods=['POST'])
def zone_delete(zone_id):
    zone = Zone.query.get_or_404(zone_id)
    db.session.delete(zone)
    db.session.commit()
    flash('Zone supprimée.', 'info')
    return redirect(url_for('zones'))


# -------------------- PLANTES --------------------
@app.route('/zone/<int:zone_id>/plant/add', methods=['GET', 'POST'])
def plant_add(zone_id):
    zone = Zone.query.get_or_404(zone_id)
    form = PlantForm()
    if form.validate_on_submit():
        plant = Plant(
            name=form.name.data,
            required_sunlight=form.required_sunlight.data,
            water_needs=form.water_needs.data,
            growth_days=form.growth_days.data,
            stage=form.stage.data,
            planted_at=form.planted_at.data or None,
            zone=zone
        )
        db.session.add(plant)
        db.session.commit()
        flash('Plante ajoutée.', 'success')
        return redirect(url_for('zones'))
    return render_template('plant_form.html', form=form, zone=zone, action='Ajouter')


@app.route('/plant/<int:plant_id>/edit', methods=['GET', 'POST'])
def plant_edit(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    form = PlantForm(obj=plant)
    if form.validate_on_submit():
        plant.name = form.name.data
        plant.required_sunlight = form.required_sunlight.data
        plant.water_needs = form.water_needs.data
        plant.growth_days = form.growth_days.data
        plant.stage = form.stage.data
        plant.planted_at = form.planted_at.data or plant.planted_at
        db.session.commit()
        flash('Plante mise à jour.', 'success')
        return redirect(url_for('zones'))
    return render_template('plant_form.html', form=form, zone=plant.zone, action='Modifier')


@app.route('/plant/<int:plant_id>/delete', methods=['POST'])
def plant_delete(plant_id):
    plant = Plant.query.get_or_404(plant_id)
    db.session.delete(plant)
    db.session.commit()
    flash('Plante supprimée.', 'info')
    return redirect(url_for('zones'))


# -------------------- VISUALISATION --------------------
@app.route('/map')
def garden_map():
    garden = get_garden()
    return render_template('garden_map.html', garden=garden)


# --------------------------------------------------------------
if __name__ == '__main__':
    app.run(debug=True)
