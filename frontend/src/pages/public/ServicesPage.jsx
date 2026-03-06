import React from 'react';
import { Link } from 'react-router-dom';
import { Button } from '../../components/ui/button';
import { Card, CardContent } from '../../components/ui/card';
import {
  Droplets,
  Building2,
  Route,
  Trees,
  FileText,
  FolderKanban,
  ArrowRight,
  CheckCircle,
  Shield,
  Wrench,
  Lightbulb,
} from 'lucide-react';

const ServicesPage = () => {
  const services = [
    {
      id: '01',
      icon: Droplets,
      title: 'Gestion des eaux',
      description: 'Notre équipe est spécialisée dans la gestion et la supervision de projets d\'hydrologie et d\'hydraulique, garantissant des solutions efficaces et durables aux défis liés à l\'eau dans les environnements urbains. Nous nous engageons à fournir des résultats de haute qualité qui répondent aux exigences uniques de chaque projet.',
      details: [
        'Distribution, assainissement et drainage',
        'Gestion des eaux pluviales',
        'Réseaux d\'aqueduc et d\'égouts',
        'Solutions vertes et infrastructures naturelles',
      ],
      approaches: [
        { title: 'Cadre préventif', desc: 'Anticiper pour mieux protéger – planification stratégique de la gestion pluviale.' },
        { title: 'Cadre curatif', desc: 'Intervenir après les sinistres – rapports techniques et solutions durables.' },
        { title: 'Cadre spécifique', desc: 'Innover et adapter – recherche appliquée et formation des gestionnaires.' },
      ],
    },
    {
      id: '02',
      icon: Building2,
      title: 'Gestion des actifs',
      description: 'Nous développons des solutions sur mesure en gestion d\'actifs municipaux et institutionnels. L\'expertise de la firme permet la mise en place de systèmes de gestion intégrée et la formation des intervenants pour assurer la pérennité et l\'efficacité des infrastructures.',
      details: [
        'Systèmes de gestion intégrée',
        'Formation des intervenants',
        'Pérennité des infrastructures',
        'Efficacité opérationnelle',
      ],
    },
    {
      id: '03',
      icon: Route,
      title: 'Conception et gestion durable des infrastructures',
      description: 'Nous nous spécialisons dans la conception et la gestion durable du drainage des infrastructures routières et ferroviaires, avec pour objectif de prévenir les inondations, protéger les chaussées et assurer leur longévité.',
      details: [
        'Drainage des routes et autoroutes',
        'Infrastructures ferroviaires',
        'Prévention des inondations',
        'Protection et longévité des chaussées',
      ],
    },
    {
      id: '04',
      icon: Trees,
      title: 'Aménagement paysager',
      description: 'Portée par une vision contemporaine de l\'espace, la firme valorise les qualités et le potentiel de chaque lieu pour concevoir des environnements extérieurs esthétiques, fonctionnels et durables. Chaque projet vise à améliorer la qualité de vie des usagers.',
      details: [
        'Vision contemporaine de l\'espace',
        'Environnements esthétiques et fonctionnels',
        'Approche respectueuse de la nature',
        'Amélioration de la qualité de vie',
      ],
    },
    {
      id: '05',
      icon: FileText,
      title: 'Normes, règlements et guides techniques',
      description: 'Nous élaborons des normes, règlements et guides techniques pour une gestion durable des réseaux d\'eau potable, d\'eaux usées et pluviales. Notre expertise permet d\'adapter les infrastructures aux enjeux climatiques.',
      details: [
        'Lignes directrices adaptées',
        'Résilience face aux événements extrêmes',
        'Optimisation de la gestion de l\'eau',
        'Conformité réglementaire',
      ],
    },
    {
      id: '06',
      icon: FolderKanban,
      title: 'Gestion de projet',
      description: 'PEY accompagne les organisations dans la mise en place de systèmes de gestion de projet intégrés et efficaces. Grâce à son expertise, la firme forme les intervenants, structure les processus et assure un encadrement rigoureux.',
      details: [
        'Systèmes de gestion intégrés',
        'Formation des intervenants',
        'Structuration des processus',
        'Encadrement rigoureux',
      ],
    },
  ];

  return (
    <div data-testid="services-page">
      {/* Hero Section */}
      <section className="bg-[#1D1D1B] py-20 lg:py-24">
        <div className="container-app">
          <div className="max-w-3xl">
            <p className="text-[#FFD537] font-semibold mb-4 animate-fadeIn">PLURIDISCIPLINAIRES</p>
            <h1 className="font-heading text-4xl sm:text-5xl font-bold text-white mb-6 animate-fadeIn">
              Notre expertise
            </h1>
            <p className="text-xl text-white/70 leading-relaxed animate-fadeIn animation-delay-100">
              Chez PEY Consultants, nous mettons à profit une expertise diversifiée dans le domaine de l'ingénierie, avec un savoir-faire reconnu en hydrologie et en hydraulique urbaine, en gestion de l'eau, ainsi qu'en conception d'infrastructures municipales.
            </p>
          </div>
        </div>
      </section>

      {/* Introduction */}
      <section 
        className="py-12"
        style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
      >
        <div className="container-app">
          <p className="text-center text-[#1D1D1B] text-lg font-medium max-w-3xl mx-auto">
            Notre champ d'intervention s'étend à plusieurs secteurs clés, toujours avec une approche durable, innovante et adaptée aux besoins des collectivités.
          </p>
        </div>
      </section>

      {/* Services List */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="space-y-16">
            {services.map((service, index) => (
              <div 
                key={service.id}
                className={`grid lg:grid-cols-2 gap-12 items-start ${index % 2 === 1 ? 'lg:flex-row-reverse' : ''}`}
              >
                <div className={index % 2 === 1 ? 'lg:order-2' : ''}>
                  <div className="flex items-center gap-4 mb-6">
                    <div 
                      className="w-16 h-16 rounded-xl flex items-center justify-center"
                      style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
                    >
                      <service.icon className="w-8 h-8 text-[#F9B438]" />
                    </div>
                    <div>
                      <span className="text-[#F9B438] font-bold text-sm">{service.id}.</span>
                      <h2 className="font-heading text-2xl font-bold text-[#1D1D1B]">{service.title}</h2>
                    </div>
                  </div>
                  
                  <p className="text-neutral-600 leading-relaxed mb-6">
                    {service.description}
                  </p>

                  <ul className="space-y-3 mb-6">
                    {service.details.map((detail, idx) => (
                      <li key={idx} className="flex items-center gap-3">
                        <div 
                          className="w-6 h-6 rounded-full flex items-center justify-center flex-shrink-0"
                          style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.2) 0%, rgba(249,180,56,0.2) 100%)' }}
                        >
                          <CheckCircle className="w-4 h-4 text-[#F9B438]" />
                        </div>
                        <span className="text-neutral-700">{detail}</span>
                      </li>
                    ))}
                  </ul>

                  {service.approaches && (
                    <div className="space-y-3">
                      {service.approaches.map((approach, idx) => (
                        <div key={idx} className="p-4 bg-neutral-50 rounded-lg">
                          <p className="font-semibold text-[#1D1D1B] mb-1">{approach.title}</p>
                          <p className="text-neutral-600 text-sm">{approach.desc}</p>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
                
                <div className={index % 2 === 1 ? 'lg:order-1' : ''}>
                  <Card className="overflow-hidden">
                    <div className="aspect-[4/3] bg-neutral-100 flex items-center justify-center">
                      <service.icon className="w-24 h-24 text-neutral-200" />
                    </div>
                  </Card>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Water Management Deep Dive */}
      <section className="section-padding bg-neutral-50">
        <div className="container-app">
          <div className="text-center mb-12">
            <p className="text-[#F9B438] font-semibold mb-2">FOCUS</p>
            <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-4">
              Gestion des eaux de ruissellement
            </h2>
            <p className="text-neutral-600 max-w-3xl mx-auto">
              Qu'il s'agisse de milieux urbains ou ruraux, nos interventions couvrent l'ensemble du cycle de l'eau : distribution, assainissement, drainage et gestion des eaux pluviales.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            <Card>
              <CardContent className="p-6">
                <Shield className="w-10 h-10 text-[#F9B438] mb-4" />
                <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Cadre préventif</h3>
                <p className="text-neutral-600 text-sm">
                  Anticiper pour mieux protéger. Planification stratégique, diagnostics techniques et plans d'actions concrets.
                </p>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="p-6">
                <Wrench className="w-10 h-10 text-[#F9B438] mb-4" />
                <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Cadre curatif</h3>
                <p className="text-neutral-600 text-sm">
                  Intervenir après les sinistres. Rapports techniques, analyse des zones sinistrées et solutions durables.
                </p>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="p-6">
                <Lightbulb className="w-10 h-10 text-[#F9B438] mb-4" />
                <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Cadre spécifique</h3>
                <p className="text-neutral-600 text-sm">
                  Innover et adapter. Recherche appliquée avec Polytechnique Montréal et formation des gestionnaires.
                </p>
              </CardContent>
            </Card>
          </div>

          <div className="mt-12 p-8 bg-white rounded-xl shadow-lg">
            <div className="flex items-start gap-4">
              <div 
                className="w-12 h-12 rounded-full flex items-center justify-center flex-shrink-0"
                style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
              >
                <Droplets className="w-6 h-6 text-[#1D1D1B]" />
              </div>
              <div>
                <h3 className="font-heading font-semibold text-xl mb-2 text-[#1D1D1B]">Notre objectif</h3>
                <p className="text-neutral-600">
                  Accompagner nos clients vers une gestion intégrée, durable et résiliente des ressources en eau, adaptée aux enjeux climatiques actuels et aux besoins des collectivités de demain.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Formations Section */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            <div>
              <p className="text-[#F9B438] font-semibold mb-2">FORMATIONS</p>
              <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-6">
                Développez vos compétences
              </h2>
              <p className="text-neutral-600 leading-relaxed mb-6">
                Découvrez la formation en ligne de Genium360 sur le Règlement 20-030 de la Ville de Montréal, axée sur les branchements, la gestion des eaux pluviales et le plan directeur.
              </p>
              <p className="text-neutral-600 leading-relaxed mb-6">
                Ce webinaire interactif, animé par l'ingénieur civil Bérenger Ypou, offre une compréhension approfondie des exigences réglementaires, des outils disponibles et des applications pratiques pour les professionnels du domaine.
              </p>
              <p className="text-neutral-600 leading-relaxed mb-8">
                Il s'adresse aux ingénieurs, architectes, urbanistes et gestionnaires impliqués dans des projets municipaux ou privés.
              </p>
              <a 
                href="https://www.genium360.ca/fr-ca/formation/formation-en-ligne-webinaire/reglement-20-030-de-la-ville-de-montreal-volet-branchements-gestion-des-eaux-pluviales-plan-directeur-assujettissements-exigences-et-applications/S99397"
                target="_blank"
                rel="noopener noreferrer"
              >
                <Button variant="outline">
                  En savoir plus sur la formation
                  <ArrowRight className="w-4 h-4 ml-2" />
                </Button>
              </a>
            </div>
            <Card className="p-8 text-center">
              <FileText className="w-20 h-20 text-[#F9B438] mx-auto mb-6" />
              <h3 className="font-heading text-xl font-semibold text-[#1D1D1B] mb-2">
                Règlement 20-030
              </h3>
              <p className="text-neutral-600 mb-4">Ville de Montréal</p>
              <div 
                className="inline-block px-4 py-2 rounded-full text-sm font-semibold text-[#1D1D1B]"
                style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.2) 0%, rgba(249,180,56,0.2) 100%)' }}
              >
                Formation disponible
              </div>
            </Card>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-[#1D1D1B] py-16">
        <div className="container-app text-center">
          <h2 className="font-heading text-2xl sm:text-3xl font-bold text-white mb-4">
            Besoin d'expertise en ingénierie?
          </h2>
          <p className="text-white/60 mb-8 max-w-xl mx-auto">
            Contactez notre équipe pour discuter de vos besoins spécifiques et obtenir une soumission personnalisée.
          </p>
          <Link to="/contact">
            <Button size="lg">
              Demander une soumission
              <ArrowRight className="w-4 h-4 ml-2" />
            </Button>
          </Link>
        </div>
      </section>
    </div>
  );
};

export default ServicesPage;
