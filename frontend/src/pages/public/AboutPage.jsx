import React from 'react';
import { Link } from 'react-router-dom';
import { Button } from '../../components/ui/button';
import { Card, CardContent } from '../../components/ui/card';
import {
  Leaf,
  Lightbulb,
  Users,
  ArrowRight,
  CheckCircle,
  Target,
  Shield,
} from 'lucide-react';

const AboutPage = () => {
  const values = [
    {
      icon: Leaf,
      title: 'Durabilité',
      description: 'C\'est la pierre angulaire de notre mission. Cette valeur soutient notre vision à long terme et notre engagement environnemental car nous agissons pour une gestion durable des eaux, des infrastructures et de l\'aménagement du territoire.',
    },
    {
      icon: Lightbulb,
      title: 'Expertise technique',
      description: 'La force de PEY réside dans la haute technicité de ses services. Nos compétences en hydrologie, infrastructures vertes, drainage urbain et gestion de projet nous permettent de résoudre des enjeux complexes.',
    },
    {
      icon: Users,
      title: 'Collaboration',
      description: 'Étant un consortium pluridisciplinaire, la collaboration interprofessionnelle est au cœur de notre fonctionnement.',
    },
  ];

  return (
    <div data-testid="about-page">
      {/* Hero Section */}
      <section className="bg-[#1D1D1B] py-20 lg:py-24">
        <div className="container-app">
          <div className="max-w-3xl">
            <p className="text-[#FFD537] font-semibold mb-4 animate-fadeIn">NOTRE ADN</p>
            <h1 className="font-heading text-4xl sm:text-5xl font-bold text-white mb-6 animate-fadeIn">
              À propos de nous
            </h1>
            <p className="text-xl text-white/70 leading-relaxed animate-fadeIn animation-delay-100">
              Nous rassemblons une équipe multidisciplinaire d'experts engagés dans la mise en œuvre de solutions durables et adaptées aux réalités territoriales.
            </p>
          </div>
        </div>
      </section>

      {/* Introduction Section */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            <div>
              <img
                src="https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=800&q=80"
                alt="Infrastructure hydraulique"
                className="rounded-xl shadow-2xl w-full object-cover h-[400px]"
              />
            </div>
            <div>
              <p className="text-neutral-600 text-lg leading-relaxed mb-6">
                Notre approche intégrée combine ingénierie, hydrologie urbaine, hydraulique, aménagement du territoire et innovation technologique.
              </p>
              <p className="text-neutral-600 leading-relaxed mb-6">
                Grâce à une rigueur scientifique éprouvée, à la modélisation avancée, à l'utilisation d'infrastructures vertes, à la planification stratégique et aux relevés par drone, nous proposons des solutions fiables, évolutives et parfaitement alignées sur les enjeux d'adaptation aux changements climatiques.
              </p>
              <div 
                className="p-6 rounded-xl"
                style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.1) 0%, rgba(249,180,56,0.1) 100%)' }}
              >
                <p className="text-[#1D1D1B] font-medium italic">
                  « Chez PEY Consultants, nous sommes convaincus qu'un environnement urbain résilient repose sur une gestion responsable, durable et innovante de l'eau. »
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Mission Section */}
      <section 
        className="py-20"
        style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
      >
        <div className="container-app">
          <div className="max-w-4xl mx-auto text-center">
            <Target className="w-16 h-16 text-[#1D1D1B] mx-auto mb-6" />
            <h2 className="font-heading text-3xl sm:text-4xl font-bold text-[#1D1D1B] mb-6">
              Notre mission
            </h2>
            <p className="text-[#1D1D1B]/80 text-lg leading-relaxed mb-6">
              Protéger l'environnement et renforcer la sécurité des collectivités en concevant des solutions de génie adaptées aux défis actuels, tout en préservant les ressources pour les générations à venir.
            </p>
            <p className="text-[#1D1D1B]/80 leading-relaxed">
              Chez PEY Consultants, nous façonnons l'ingénierie de demain au service des villes durables. Concevoir des solutions d'ingénierie innovantes et sur mesure, adaptées aux défis croissants des milieux urbains, de la gestion des eaux et des infrastructures vertes.
            </p>
          </div>
        </div>
      </section>

      {/* Conviction Section */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            <div>
              <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-6 section-header">
                Notre conviction
              </h2>
              <p className="text-neutral-600 text-lg leading-relaxed mb-6 mt-8">
                Nous sommes animés par une conviction forte : chaque projet est une occasion de générer un impact positif et durable.
              </p>
              <p className="text-neutral-600 leading-relaxed mb-8">
                Grâce à une approche alliant expertise technique, créativité et responsabilité environnementale, nous accompagnons nos clients vers des transformations concrètes, résilientes et porteuses d'avenir.
              </p>
              <ul className="space-y-4">
                {[
                  'Impact positif et durable sur chaque projet',
                  'Expertise technique et créativité combinées',
                  'Responsabilité environnementale au cœur de nos actions',
                  'Transformations concrètes et résilientes',
                ].map((item, index) => (
                  <li key={index} className="flex items-center gap-3">
                    <div 
                      className="w-6 h-6 rounded-full flex items-center justify-center flex-shrink-0"
                      style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.2) 0%, rgba(249,180,56,0.2) 100%)' }}
                    >
                      <CheckCircle className="w-4 h-4 text-[#F9B438]" />
                    </div>
                    <span className="text-neutral-700">{item}</span>
                  </li>
                ))}
              </ul>
            </div>
            <div>
              <img
                src="https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&w=800&q=80"
                alt="Projet d'infrastructure"
                className="rounded-xl shadow-2xl w-full object-cover h-[450px]"
              />
            </div>
          </div>
        </div>
      </section>

      {/* History Section */}
      <section className="section-padding bg-neutral-50">
        <div className="container-app">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            <div className="order-2 lg:order-1">
              <img
                src="https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=800&q=80"
                alt="Ville moderne"
                className="rounded-xl shadow-2xl w-full object-cover h-[400px]"
              />
            </div>
            <div className="order-1 lg:order-2">
              <p className="text-[#F9B438] font-semibold mb-2">NOTRE PARCOURS</p>
              <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-6">
                Depuis 2020
              </h2>
              <p className="text-neutral-600 leading-relaxed mb-6">
                Nous accompagnons les institutions, les villes, les secteurs résidentiels, industriels et publics dans la planification, la conception et la mise en œuvre de projets liés à :
              </p>
              <ul className="space-y-3 mb-6">
                {[
                  'La gestion des eaux de ruissellement',
                  'Le drainage durable des routes et voies ferrées',
                  'L\'aménagement paysager écologique',
                  'La valorisation des actifs municipaux',
                ].map((item, index) => (
                  <li key={index} className="flex items-center gap-3">
                    <div 
                      className="w-2 h-2 rounded-full"
                      style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
                    />
                    <span className="text-neutral-700">{item}</span>
                  </li>
                ))}
              </ul>
              <p className="text-neutral-600 leading-relaxed">
                Notre force réside dans notre <strong>flexibilité</strong>, notre <strong>efficacité</strong> et notre engagement à offrir des résultats concrets, durables et de haute qualité.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Values Section */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="text-center mb-12">
            <p className="text-[#F9B438] font-semibold mb-2">CE QUI NOUS GUIDE</p>
            <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-4">
              Nos valeurs
            </h2>
            <p className="text-neutral-600 max-w-2xl mx-auto">
              Les principes fondamentaux qui définissent notre approche et notre culture d'entreprise.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            {values.map((value, index) => (
              <Card 
                key={index} 
                className="group animate-fadeIn"
                style={{ animationDelay: `${index * 100}ms` }}
              >
                <CardContent className="p-8">
                  <div 
                    className="w-16 h-16 rounded-xl flex items-center justify-center mb-6 transition-all duration-300 group-hover:scale-110"
                    style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
                  >
                    <value.icon className="w-8 h-8 text-[#F9B438]" />
                  </div>
                  <h3 className="font-heading font-semibold text-xl mb-3 text-[#1D1D1B]">{value.title}</h3>
                  <p className="text-neutral-600 leading-relaxed">{value.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-[#1D1D1B] py-16">
        <div className="container-app text-center">
          <h2 className="font-heading text-2xl sm:text-3xl font-bold text-white mb-4">
            Travaillons ensemble
          </h2>
          <p className="text-white/60 mb-8 max-w-xl mx-auto">
            Discutons de votre prochain projet d'infrastructure durable.
          </p>
          <Link to="/contact">
            <Button size="lg">
              Nous contacter
              <ArrowRight className="w-4 h-4 ml-2" />
            </Button>
          </Link>
        </div>
      </section>
    </div>
  );
};

export default AboutPage;
