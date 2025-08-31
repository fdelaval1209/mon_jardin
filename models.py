from datetime import date
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Garden(db.Model):
    __tablename__ = "gardens"
    id = db.Column(db.Integer, primary_key=True)
    width = db.Column(db.Integer, nullable=False)  # mètres
    height = db.Column(db.Integer, nullable=False)  # mètres
    sunlight = db.Column(db.String(30), nullable=False)  # plein soleil / mixtes / ombre partielle
    zones = db.relationship('Zone', backref='garden', cascade="all, delete-orphan")


class Zone(db.Model):
    __tablename__ = "zones"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    x = db.Column(db.Integer, nullable=False)  # coin inférieur gauche
    y = db.Column(db.Integer, nullable=False)
    w = db.Column(db.Integer, nullable=False)  # largeur
    h = db.Column(db.Integer, nullable=False)  # hauteur
    garden_id = db.Column(db.Integer, db.ForeignKey('gardens.id'), nullable=False)
    plants = db.relationship('Plant', backref='zone', cascade="all, delete-orphan")


class Plant(db.Model):
    __tablename__ = "plants"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    required_sunlight = db.Column(db.String(30))
    water_needs = db.Column(db.String(30))
    growth_days = db.Column(db.Integer)  # durée totale de croissance
    stage = db.Column(db.String(30), default='germination')
    planted_at = db.Column(db.Date, default=date.today)
    zone_id = db.Column(db.Integer, db.ForeignKey('zones.id'), nullable=False)

    @property
    def age_days(self):
        """Nombre de jours depuis l'implantation."""
        return (date.today() - self.planted_at).days

    @property
    def progress(self):
        """Pourcentage de progression théorique."""
        if not self.growth_days:
            return None
        return min(100, int(self.age_days / self.growth_days * 100))
