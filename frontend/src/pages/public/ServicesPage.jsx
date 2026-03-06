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
  GraduationCap,
  Target,
  BookOpen,
} from 'lucide-react';

const ServicesPage = () => {
  const services = [
    {
      id: '01',
      icon: Droplets,
      title: 'Gestion intégrée des eaux',
      description: 'Nous intervenons sur l\'ensemble du cycle de l\'eau en milieu urbain, de la planification à l\'optimisation des réseaux existants.',
      details: [
        'Modélisation hydraulique des réseaux de drainage et de gestion des eaux (PCSWMM / HECRAS)',
        'Gestion des eaux pluviales et contrôle des débits',
        'Réseaux d\'aqueduc et d\'égouts',
        'Études de capacité résiduelle',
        'Intégration d\'infrastructures vertes',
        'Stratégies de compensation et optimisation à l\'échelle des bassins versants',
      ],
      approaches: [
        { title: 'Approche préventive', desc: 'Anticiper pour mieux protéger – planification stratégique, diagnostics techniques et plans d\'action visant à anticiper les risques.' },
        { title: 'Approche curative', desc: 'Intervenir après les sinistres – analyse post-sinistre, rapports techniques, évaluation des défaillances et recommandations correctives durables.' },
        { title: 'Approche spécifique et innovante', desc: 'Innover et adapter – recherche appliquée, développement méthodologique et formation spécialisée.' },
      ],
    },
    {
      id: '02',
      icon: Building2,
      title: 'Gestion et valorisation des actifs municipaux',
      description: 'Nous accompagnons les organisations dans l\'optimisation et la pérennisation de leurs infrastructures.',
      details: [
        'Développement de systèmes de gestion intégrée',
        'Analyse de performance des réseaux',
        'Priorisation des interventions',
        'Formation des équipes techniques',
        'Outils d\'aide à la décision',
      ],
      objective: 'Maximiser la durée de vie des actifs tout en optimisant les investissements publics.',
    },
    {
      id: '03',
      icon: Route,
      title: 'Conception durable des infrastructures de transport',
      description: 'Nous concevons des solutions de drainage et de gestion hydraulique adaptées aux infrastructures routières et ferroviaires.',
      details: [
        'Drainage durable des routes et autoroutes',
        'Gestion hydraulique des plateformes ferroviaires',
        'Prévention des inondations et érosion',
        'Protection et longévité des chaussées',
      ],
      objective: 'Améliorer la performance hydraulique et la résilience des ouvrages.',
    },
    {
      id: '04',
      icon: Trees,
      title: 'Aménagement et infrastructures vertes',
      description: 'Nous intégrons les solutions fondées sur la nature dans la planification urbaine.',
      details: [
        'Bassins de biorétention',
        'Aménagement paysager écologique',
        'Systèmes d\'infiltration et de rétention',
        'Valorisation des espaces urbains',
      ],
      objective: 'Favoriser des environnements fonctionnels, esthétiques et adaptés aux enjeux climatiques.',
    },
    {
      id: '05',
      icon: FileText,
      title: 'Normes, cadres réglementaires et guides techniques',
      description: 'Nous contribuons à l\'élaboration et à l\'application de normes encadrant la gestion durable des réseaux municipaux.',
      details: [
        'Lignes directrices techniques',
        'Adaptation et résilience face aux événements climatiques extrêmes',
        'Conformité réglementaire',
        'Optimisation des cadres de gestion de l\'eau',
      ],
      objective: 'Aider les organisations à structurer des pratiques robustes et adaptées aux réalités territoriales.',
    },
    {
      id: '06',
      icon: FolderKanban,
      title: 'Gestion de projet',
      description: 'Nous assurons un encadrement rigoureux des mandats, de la planification à la livraison.',
      details: [
        'Structuration des processus',
        'Coordination multidisciplinaire',
        'Contrôle qualité',
        'Suivi technique et réglementaire',
      ],
      objective: 'Efficacité, transparence et performance.',
    },
  ];

  const formations = [
    {
      title: 'Règlement 20-030 – Ville de Montréal',
      description: 'Formation offerte notamment en collaboration avec Genium360. Ce webinaire interactif, animé par l\'ingénieur civil Bérenger Ypou, permet de :',
      points: [
        'Comprendre les exigences du Règlement 20-030',
        'Maîtriser les notions liées aux branchements et à la gestion des eaux pluviales',
        'Interpréter les obligations en matière de plan directeur',
        'Appliquer concrètement les exigences réglementaires aux projets municipaux et privés',
      ],
    },
    {
      title: 'Modélisation des systèmes de gestion des eaux pluviales',
      description: 'Formation spécialisée portant sur :',
      points: [
        'La modélisation des ouvrages de gestion des eaux de pluie',
        'L\'analyse des débits admissibles et des volumes de rétention',
        'L\'application du Règlement 20-030 à l\'échelle des bassins versants',
        'La validation des scénarios de conformité',
      ],
    },
    {
      title: 'Formation PCSWMM – Niveau 1 Fondamentaux',
      description: 'Introduction à la modélisation hydrologique :',
      points: [
        'Introduction à la modélisation hydrologique',
        'Paramétrage des bassins versants',
        'Simulation des réseaux d\'égouts',
        'Analyse des résultats et interprétation',
      ],
    },
    {
      title: 'Formation PCSWMM – Niveau 2 Approfondissement',
      description: 'Formation avancée sur les techniques de modélisation :',
      points: [
        'Calibration et validation des modèles',
        'Analyse des capacités résiduelles',
        'Simulation d\'événements pluvieux extrêmes',
        'Stratégies d\'optimisation des réseaux',
      ],
    },
    {
      title: 'Modélisation avancée avec PCSWMM',
      description: 'Formation destinée aux professionnels expérimentés :',
      points: [
        'Programmation des règles de contrôle',
        'Modélisation des LID (Low Impact Development)',
        'Intégration des systèmes de pompage',
        'Analyse des intercepteurs',
        'Optimisation dynamique des réseaux complexes',
      ],
    },
    {
      title: 'Perspectives et défis en gestion durable des eaux pluviales',
      description: 'Formation stratégique portant sur :',
      points: [
        'Les enjeux climatiques et l\'intensification des pluies',
        'L\'évolution des cadres réglementaires',
        'Les stratégies de compensation sectorielle',
        'L\'intégration des infrastructures vertes',
        'Les approches innovantes en planification urbaine',
      ],
    },
  ];

  const publicCible = [
    'Ingénieurs civils et hydrauliques',
    'Architectes et urbanistes',
    'Gestionnaires municipaux',
    'Professionnels impliqués dans des projets d\'infrastructures publiques et privées',
  ];

  return (
    <div data-testid="services-page">
      {/* Hero Section */}
      <section className="bg-[#1D1D1B] py-20 lg:py-24">
        <div className="container-app">
          <div className="max-w-3xl">
            <p className="text-[#FFD537] font-semibold mb-4 animate-fadeIn">EXPERTISE PLURIDISCIPLINAIRE</p>
            <h1 className="font-heading text-4xl sm:text-5xl font-bold text-white mb-6 animate-fadeIn">
              Une expertise spécialisée au service des infrastructures urbaines
            </h1>
            <p className="text-xl text-white/70 leading-relaxed animate-fadeIn animation-delay-100">
              PEY Consultants met à profit une expertise technique pointue en ingénierie municipale, avec une spécialisation reconnue en hydrologie urbaine, modélisation hydraulique et gestion intégrée de l'eau.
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
            Notre approche combine analyse scientifique, planification stratégique et conception durable afin d'optimiser la performance des infrastructures et de renforcer la résilience des collectivités.
          </p>
        </div>
      </section>

      {/* Services List */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="space-y-20">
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
                      <li key={idx} className="flex items-start gap-3">
                        <div 
                          className="w-6 h-6 rounded-full flex items-center justify-center flex-shrink-0 mt-0.5"
                          style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.2) 0%, rgba(249,180,56,0.2) 100%)' }}
                        >
                          <CheckCircle className="w-4 h-4 text-[#F9B438]" />
                        </div>
                        <span className="text-neutral-700">{detail}</span>
                      </li>
                    ))}
                  </ul>

                  {service.objective && (
                    <div className="p-4 bg-neutral-50 rounded-lg border-l-4 border-[#F9B438]">
                      <p className="text-neutral-700">
                        <strong>Notre objectif :</strong> {service.objective}
                      </p>
                    </div>
                  )}

                  {service.approaches && (
                    <div className="space-y-3 mt-6">
                      <p className="font-semibold text-[#1D1D1B] mb-3">Nos cadres d'intervention</p>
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

      {/* Water Management Deep Dive - FOCUS */}
      <section className="section-padding bg-neutral-50">
        <div className="container-app">
          <div className="text-center mb-12">
            <p className="text-[#F9B438] font-semibold mb-2">FOCUS</p>
            <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-4">
              Gestion des eaux de ruissellement
            </h2>
            <p className="text-neutral-600 max-w-3xl mx-auto">
              La gestion des eaux de ruissellement constitue un pilier central de notre expertise. Qu'il s'agisse de milieux urbains ou ruraux, nos interventions couvrent l'ensemble du cycle de l'eau, incluant l'analyse hydrologique, la modélisation hydraulique, le drainage, l'assainissement et l'optimisation des réseaux.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8 mb-12">
            <Card>
              <CardContent className="p-6">
                <Shield className="w-10 h-10 text-[#F9B438] mb-4" />
                <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Approche préventive</h3>
                <p className="text-neutral-600 text-sm font-medium mb-2">Anticiper pour mieux protéger.</p>
                <ul className="text-neutral-600 text-sm space-y-1">
                  <li>• Planification stratégique à l'échelle des bassins versants</li>
                  <li>• Diagnostics hydrologiques et hydrauliques</li>
                  <li>• Modélisation des scénarios de pluie de conception</li>
                  <li>• Plans d'action et stratégies de mitigation</li>
                </ul>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="p-6">
                <Wrench className="w-10 h-10 text-[#F9B438] mb-4" />
                <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Approche curative</h3>
                <p className="text-neutral-600 text-sm font-medium mb-2">Intervenir avec rigueur après les sinistres.</p>
                <ul className="text-neutral-600 text-sm space-y-1">
                  <li>• Rapports techniques post-événement</li>
                  <li>• Analyse des zones sinistrées et des défaillances</li>
                  <li>• Évaluation des capacités résiduelles</li>
                  <li>• Recommandations correctives durables</li>
                </ul>
              </CardContent>
            </Card>
            <Card>
              <CardContent className="p-6">
                <Lightbulb className="w-10 h-10 text-[#F9B438] mb-4" />
                <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">Approche innovante</h3>
                <p className="text-neutral-600 text-sm font-medium mb-2">Innover pour mieux s'adapter.</p>
                <ul className="text-neutral-600 text-sm space-y-1">
                  <li>• Recherche appliquée et développement méthodologique</li>
                  <li>• Collaboration académique et technique</li>
                  <li>• Formation des gestionnaires et professionnels</li>
                  <li>• Intégration de solutions fondées sur la nature</li>
                </ul>
              </CardContent>
            </Card>
          </div>

          <div className="p-8 bg-white rounded-xl shadow-lg">
            <div className="flex items-start gap-4">
              <div 
                className="w-12 h-12 rounded-full flex items-center justify-center flex-shrink-0"
                style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
              >
                <Target className="w-6 h-6 text-[#1D1D1B]" />
              </div>
              <div>
                <h3 className="font-heading font-semibold text-xl mb-2 text-[#1D1D1B]">Notre objectif</h3>
                <p className="text-neutral-600">
                  Accompagner nos clients vers une gestion intégrée, structurée et résiliente des ressources en eau. Nous développons des solutions adaptées aux enjeux climatiques actuels, aux exigences réglementaires et aux réalités territoriales, afin de soutenir des collectivités plus sécuritaires et durables.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Formations Section */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="text-center mb-12">
            <p className="text-[#F9B438] font-semibold mb-2">FORMATIONS</p>
            <h2 className="font-heading text-3xl font-bold text-[#1D1D1B] mb-4">
              Développer les compétences en gestion durable des eaux
            </h2>
            <p className="text-neutral-600 max-w-3xl mx-auto">
              PEY Consultants contribue activement au transfert de connaissances et au perfectionnement des professionnels œuvrant dans le domaine de l'ingénierie municipale et de la gestion des eaux pluviales. Nos formations s'appuient sur une expertise terrain approfondie, une maîtrise des cadres réglementaires et une pratique avancée de la modélisation hydrologique et hydraulique.
            </p>
          </div>

          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-12">
            {formations.map((formation, index) => (
              <Card key={index} className="h-full">
                <CardContent className="p-6">
                  <div 
                    className="w-12 h-12 rounded-xl flex items-center justify-center mb-4"
                    style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
                  >
                    <GraduationCap className="w-6 h-6 text-[#F9B438]" />
                  </div>
                  <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">{formation.title}</h3>
                  <p className="text-neutral-600 text-sm mb-3">{formation.description}</p>
                  <ul className="text-neutral-600 text-sm space-y-1">
                    {formation.points.map((point, idx) => (
                      <li key={idx} className="flex items-start gap-2">
                        <span className="text-[#F9B438]">•</span>
                        <span>{point}</span>
                      </li>
                    ))}
                  </ul>
                </CardContent>
              </Card>
            ))}
          </div>

          {/* Public cible */}
          <div className="grid lg:grid-cols-2 gap-8 items-center">
            <Card className="p-8">
              <div 
                className="w-16 h-16 rounded-xl flex items-center justify-center mb-6"
                style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
              >
                <BookOpen className="w-8 h-8 text-[#F9B438]" />
              </div>
              <h3 className="font-heading text-xl font-semibold text-[#1D1D1B] mb-4">Public cible</h3>
              <p className="text-neutral-600 mb-4">Nos formations s'adressent aux :</p>
              <ul className="space-y-2">
                {publicCible.map((item, index) => (
                  <li key={index} className="flex items-center gap-3">
                    <div 
                      className="w-2 h-2 rounded-full"
                      style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
                    />
                    <span className="text-neutral-700">{item}</span>
                  </li>
                ))}
              </ul>
            </Card>
            <div>
              <h3 className="font-heading text-xl font-semibold text-[#1D1D1B] mb-4">Notre engagement en formation</h3>
              <p className="text-neutral-600 leading-relaxed mb-6">
                Nous croyons que le développement des compétences est essentiel pour assurer une gestion durable, rigoureuse et conforme des infrastructures hydrauliques. À travers ces formations, PEY Consultants partage une expertise appliquée, structurée et directement transférable aux réalités professionnelles.
              </p>
              <a 
                href="https://www.genium360.ca/fr-ca/formation/formation-en-ligne-webinaire/reglement-20-030-de-la-ville-de-montreal-volet-branchements-gestion-des-eaux-pluviales-plan-directeur-assujettissements-exigences-et-applications/S99397"
                target="_blank"
                rel="noopener noreferrer"
              >
                <Button variant="outline">
                  En savoir plus sur nos formations
                  <ArrowRight className="w-4 h-4 ml-2" />
                </Button>
              </a>
            </div>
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
