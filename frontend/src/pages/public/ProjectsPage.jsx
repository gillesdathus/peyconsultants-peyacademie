import React from 'react';
import { Link } from 'react-router-dom';
import { Button } from '../../components/ui/button';
import { Card, CardContent } from '../../components/ui/card';
import { Badge } from '../../components/ui/badge';
import {
  MapPin,
  ArrowRight,
  Droplets,
  Building2,
  Route,
} from 'lucide-react';

const ProjectsPage = () => {
  const projects = [
    {
      id: 1,
      title: 'Bio-rétention dans un secteur de l\'arrondissement',
      location: 'Rosemont-La-Petite-Patrie, QC',
      category: 'Gestion des eaux',
      icon: Droplets,
      image: 'https://images.unsplash.com/photo-1449824913935-59a10b8d2000?auto=format&fit=crop&w=800&q=80',
      description: 'Mise en place de systèmes de bio-rétention pour la gestion durable des eaux pluviales dans un secteur urbain dense.',
    },
    {
      id: 2,
      title: 'Diagnostics et gestion des grands volumes de ruissellement',
      location: 'Dollard-des-Ormeaux, QC',
      category: 'Hydrologie',
      icon: Droplets,
      image: 'https://images.unsplash.com/photo-1517089596392-fb9a9033e05b?auto=format&fit=crop&w=800&q=80',
      description: 'Analyse complète et solutions de gestion pour les grands volumes de ruissellement dans la ville.',
    },
  ];

  const partners = [
    'Ville de Dollard-des-Ormeaux',
    'Espace pour la vie',
    'Arrondissement Rosemont-La-Petite-Patrie',
    'Polytechnique Montréal',
  ];

  const categories = [
    { name: 'Gestion des eaux', icon: Droplets, count: 2 },
    { name: 'Infrastructures', icon: Route, count: 0 },
    { name: 'Actifs municipaux', icon: Building2, count: 0 },
  ];

  return (
    <div data-testid="projects-page">
      {/* Hero Section */}
      <section className="bg-[#1D1D1B] py-20 lg:py-24">
        <div className="container-app">
          <div className="max-w-3xl">
            <p className="text-[#FFD537] font-semibold mb-4 animate-fadeIn">NOS RÉALISATIONS</p>
            <h1 className="font-heading text-4xl sm:text-5xl font-bold text-white mb-6 animate-fadeIn">
              Nos projets
            </h1>
            <p className="text-xl text-white/70 leading-relaxed animate-fadeIn animation-delay-100">
              Notre expertise concrétisée à travers nos réalisations au Québec et en Amérique du Nord.
            </p>
          </div>
        </div>
      </section>

      {/* Stats Banner */}
      <section 
        className="py-8"
        style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
      >
        <div className="container-app">
          <div className="flex flex-wrap justify-center gap-8 md:gap-16">
            {categories.map((cat, index) => (
              <div key={index} className="flex items-center gap-3">
                <cat.icon className="w-6 h-6 text-[#1D1D1B]" />
                <span className="text-[#1D1D1B] font-medium">{cat.name}</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Projects Grid */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="grid md:grid-cols-2 gap-8">
            {projects.map((project, index) => (
              <Card 
                key={project.id}
                className="overflow-hidden group animate-fadeIn"
                style={{ animationDelay: `${index * 100}ms` }}
              >
                <div className="relative h-64 overflow-hidden">
                  <img
                    src={project.image}
                    alt={project.title}
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-[#1D1D1B]/90 via-[#1D1D1B]/40 to-transparent" />
                  <div className="absolute top-4 left-4">
                    <Badge 
                      className="text-[#1D1D1B]"
                      style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
                    >
                      {project.category}
                    </Badge>
                  </div>
                  <div className="absolute bottom-4 left-4 right-4 text-white">
                    <div className="flex items-center gap-2 text-sm text-[#FFD537] mb-2">
                      <MapPin className="w-4 h-4" />
                      {project.location}
                    </div>
                    <h3 className="font-heading font-semibold text-xl">{project.title}</h3>
                  </div>
                </div>
                <CardContent className="p-6">
                  <p className="text-neutral-600 mb-4">{project.description}</p>
                  <div className="flex items-center gap-2">
                    <project.icon className="w-5 h-5 text-[#F9B438]" />
                    <span className="text-sm text-neutral-500">{project.category}</span>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Partners Section */}
      <section className="section-padding bg-neutral-50">
        <div className="container-app">
          <div className="text-center mb-12">
            <p className="text-[#F9B438] font-semibold mb-2">NOS PARTENAIRES</p>
            <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-4">
              Nos collaborateurs dans le paysage de l'ingénierie
            </h2>
            <p className="text-neutral-600 max-w-2xl mx-auto">
              Nous travaillons en étroite collaboration avec des institutions, des villes et des organisations pour réaliser des projets d'envergure.
            </p>
          </div>

          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            {partners.map((partner, index) => (
              <Card 
                key={index}
                className="p-6 text-center hover:shadow-lg transition-shadow"
              >
                <div 
                  className="w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4"
                  style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
                >
                  <Building2 className="w-8 h-8 text-[#F9B438]" />
                </div>
                <p className="font-medium text-[#1D1D1B] text-sm">{partner}</p>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Expertise Areas */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="text-center mb-12">
            <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-4">
              Domaines d'intervention
            </h2>
            <p className="text-neutral-600 max-w-2xl mx-auto">
              Nos projets couvrent plusieurs secteurs clés de l'ingénierie hydraulique et civile.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            <Card className="p-6 text-center group">
              <div 
                className="w-16 h-16 rounded-xl flex items-center justify-center mx-auto mb-4 group-hover:scale-110 transition-transform"
                style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
              >
                <Droplets className="w-8 h-8 text-[#F9B438]" />
              </div>
              <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Milieux urbains</h3>
              <p className="text-neutral-600 text-sm">Gestion des eaux pluviales et drainage en environnement urbain dense.</p>
            </Card>
            <Card className="p-6 text-center group">
              <div 
                className="w-16 h-16 rounded-xl flex items-center justify-center mx-auto mb-4 group-hover:scale-110 transition-transform"
                style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
              >
                <Route className="w-8 h-8 text-[#F9B438]" />
              </div>
              <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Infrastructures routières</h3>
              <p className="text-neutral-600 text-sm">Drainage et protection des routes, autoroutes et voies ferrées.</p>
            </Card>
            <Card className="p-6 text-center group">
              <div 
                className="w-16 h-16 rounded-xl flex items-center justify-center mx-auto mb-4 group-hover:scale-110 transition-transform"
                style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
              >
                <Building2 className="w-8 h-8 text-[#F9B438]" />
              </div>
              <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Secteur institutionnel</h3>
              <p className="text-neutral-600 text-sm">Projets pour les institutions publiques et municipalités.</p>
            </Card>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-[#1D1D1B] py-16">
        <div className="container-app text-center">
          <h2 className="font-heading text-2xl sm:text-3xl font-bold text-white mb-4">
            Vous avez un projet similaire?
          </h2>
          <p className="text-white/60 mb-8 max-w-xl mx-auto">
            Contactez notre équipe pour discuter de vos besoins et découvrir comment nous pouvons vous accompagner.
          </p>
          <Link to="/contact">
            <Button size="lg">
              Discuter de votre projet
              <ArrowRight className="w-4 h-4 ml-2" />
            </Button>
          </Link>
        </div>
      </section>
    </div>
  );
};

export default ProjectsPage;
