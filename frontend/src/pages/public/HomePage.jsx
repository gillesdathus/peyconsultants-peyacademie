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
  Phone,
  CheckCircle,
  Quote,
} from 'lucide-react';

const HomePage = () => {
  const services = [
    {
      icon: Droplets,
      title: 'Gestion des eaux',
      description: 'Gestion et supervision de projets d\'hydrologie et d\'hydraulique, garantissant des solutions efficaces et durables.',
    },
    {
      icon: Building2,
      title: 'Gestion des actifs',
      description: 'Solutions sur mesure en gestion d\'actifs municipaux et institutionnels.',
    },
    {
      icon: Route,
      title: 'Conception d\'infrastructures',
      description: 'Conception et gestion durable du drainage des infrastructures routières et ferroviaires.',
    },
    {
      icon: Trees,
      title: 'Aménagement paysager',
      description: 'Environnements extérieurs esthétiques, fonctionnels et durables.',
    },
    {
      icon: FileText,
      title: 'Normes et règlements',
      description: 'Élaboration de normes et guides techniques pour une gestion durable des réseaux d\'eaux.',
    },
    {
      icon: FolderKanban,
      title: 'Gestion de projet',
      description: 'Mise en place de systèmes de gestion de projet intégrés et efficaces.',
    },
  ];

  const stats = [
    { value: 'Depuis 2020', label: 'Au service des collectivités' },
    { value: '6', label: 'Domaines d\'expertise' },
    { value: 'Québec', label: 'Et Amérique du Nord' },
    { value: '100%', label: 'Engagement durable' },
  ];

  const partners = [
    'Ville de Dollard-des-Ormeaux',
    'Espace pour la vie',
    'Arrondissement Rosemont-La-Petite-Patrie',
    'Polytechnique Montréal',
  ];

  return (
    <div data-testid="home-page">
      {/* Hero Section */}
      <section
        className="relative min-h-[600px] lg:min-h-[700px] flex items-center bg-cover bg-center"
        style={{
          backgroundImage: `url('https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&w=2000&q=80')`,
        }}
      >
        <div className="absolute inset-0 bg-[#1D1D1B]/85" />
        
        <div className="container-app py-20 relative z-10">
          <div className="max-w-3xl animate-fadeIn">
            <div 
              className="inline-block px-4 py-1.5 rounded-full text-sm font-semibold mb-6 text-[#1D1D1B]"
              style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
            >
              Consortium d'ingénieurs en hydraulique et génie civil
            </div>
            <h1 className="font-heading text-4xl sm:text-5xl lg:text-6xl font-bold text-white mb-6 leading-tight">
              Construisons un
              <span 
                className="block mt-2"
                style={{ 
                  background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)',
                  WebkitBackgroundClip: 'text',
                  WebkitTextFillColor: 'transparent',
                  backgroundClip: 'text',
                }}
              >
                avenir durable
              </span>
            </h1>
            <p className="text-lg sm:text-xl text-white/70 mb-4 leading-relaxed">
              Firme d'experts en génie civil, en hydrologie et en hydraulique, nous nous spécialisons dans la gestion durable des eaux de ruissellement en milieux urbains, industriels et routiers.
            </p>
            <p className="text-base text-white/60 mb-8 leading-relaxed">
              Nous proposons également des services de conception d'infrastructures urbaines et de transport, alliant performance, durabilité et conformité aux normes environnementales les plus rigoureuses.
            </p>
            <div className="flex flex-col sm:flex-row gap-4">
              <Link to="/contact">
                <Button size="lg" className="w-full sm:w-auto" data-testid="hero-contact-btn">
                  Demander une soumission
                  <ArrowRight className="w-5 h-5 ml-2" />
                </Button>
              </Link>
              <Link to="/services">
                <Button 
                  size="lg" 
                  variant="outline-light" 
                  className="w-full sm:w-auto"
                >
                  Notre expertise
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section 
        className="py-12"
        style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
      >
        <div className="container-app">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            {stats.map((stat, index) => (
              <div key={index} className="text-center">
                <p className="font-heading text-2xl sm:text-3xl font-bold text-[#1D1D1B] mb-2">
                  {stat.value}
                </p>
                <p className="text-[#1D1D1B]/70 text-sm sm:text-base">{stat.label}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* About Preview */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="grid lg:grid-cols-2 gap-12 items-center">
            <div className="animate-fadeIn">
              <p className="text-[#F9B438] font-semibold mb-2">QUI NOUS SOMMES</p>
              <h2 className="font-heading text-3xl sm:text-4xl font-bold text-[#1D1D1B] mb-6 section-header">
                Société de génie-conseil basée au Québec
              </h2>
              <p className="text-neutral-600 mb-6 leading-relaxed mt-8">
                Nous mettons notre savoir-faire technique et notre expertise au service de projets d'envergure dans les secteurs institutionnel, commercial, résidentiel, industriel, tant publics que privés.
              </p>
              <p className="text-neutral-600 mb-6 leading-relaxed">
                Notre approche intégrée combine ingénierie, hydrologie urbaine, hydraulique, aménagement du territoire et innovation technologique. Grâce à une rigueur scientifique éprouvée et à la modélisation avancée, nous proposons des solutions fiables et évolutives.
              </p>
              <ul className="space-y-3 mb-8">
                {[
                  'Équipe multidisciplinaire d\'experts',
                  'Solutions durables et adaptées',
                  'Rigueur scientifique éprouvée',
                  'Adaptation aux changements climatiques',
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
              <Link to="/a-propos">
                <Button variant="secondary">
                  En savoir plus
                  <ArrowRight className="w-4 h-4 ml-2" />
                </Button>
              </Link>
            </div>
            <div className="relative">
              <img
                src="https://images.unsplash.com/photo-1581092160607-ee22621dd758?auto=format&fit=crop&w=800&q=80"
                alt="Ingénierie hydraulique"
                className="rounded-xl shadow-2xl w-full object-cover h-[450px]"
              />
              <div 
                className="absolute -bottom-6 -left-6 p-6 rounded-xl shadow-lg hidden md:block text-[#1D1D1B]"
                style={{ background: 'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)' }}
              >
                <p className="font-heading text-3xl font-bold">2020</p>
                <p className="text-sm font-medium">Année de fondation</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Services Section */}
      <section className="section-padding bg-neutral-50" data-testid="services-section">
        <div className="container-app">
          <div className="text-center mb-12">
            <p className="text-[#F9B438] font-semibold mb-2">PLURIDISCIPLINAIRES</p>
            <h2 className="font-heading text-3xl sm:text-4xl font-bold text-[#1D1D1B] mb-4">
              Nos domaines d'expertise
            </h2>
            <p className="text-neutral-600 max-w-2xl mx-auto mt-6">
              Chez PEY Consultants, nous mettons à profit une expertise diversifiée dans le domaine de l'ingénierie, avec un savoir-faire reconnu en hydrologie et en hydraulique urbaine.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {services.map((service, index) => (
              <Card
                key={index}
                className="group cursor-pointer animate-fadeIn"
                style={{ animationDelay: `${index * 100}ms` }}
              >
                <CardContent className="p-6">
                  <div 
                    className="w-14 h-14 rounded-xl flex items-center justify-center mb-4 transition-all duration-300"
                    style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.15) 0%, rgba(249,180,56,0.15) 100%)' }}
                  >
                    <service.icon className="w-7 h-7 text-[#F9B438]" />
                  </div>
                  <h3 className="font-heading font-semibold text-lg mb-2 text-[#1D1D1B]">{service.title}</h3>
                  <p className="text-neutral-600 text-sm">{service.description}</p>
                </CardContent>
              </Card>
            ))}
          </div>

          <div className="text-center mt-10">
            <Link to="/services">
              <Button variant="outline">
                Voir tous nos services
                <ArrowRight className="w-4 h-4 ml-2" />
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Projects Preview */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="text-center mb-12">
            <p className="text-[#F9B438] font-semibold mb-2">NOS PROJETS</p>
            <h2 className="font-heading text-3xl sm:text-4xl font-bold text-[#1D1D1B] mb-4">
              Notre expertise concrétisée
            </h2>
            <p className="text-neutral-600 max-w-2xl mx-auto">
              Découvrez nos réalisations à travers le Québec et l'Amérique du Nord.
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-8">
            <Card className="overflow-hidden group">
              <div className="relative h-64 overflow-hidden">
                <img
                  src="https://images.unsplash.com/photo-1449824913935-59a10b8d2000?auto=format&fit=crop&w=800&q=80"
                  alt="Rosemont-La-Petite-Patrie"
                  className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-[#1D1D1B]/80 to-transparent" />
                <div className="absolute bottom-4 left-4 right-4 text-white">
                  <p className="text-sm text-[#FFD537] font-medium">Rosemont-La-Petite-Patrie, QC</p>
                  <h3 className="font-heading font-semibold text-lg">Bio-rétention dans un secteur de l'arrondissement</h3>
                </div>
              </div>
            </Card>
            <Card className="overflow-hidden group">
              <div className="relative h-64 overflow-hidden">
                <img
                  src="https://images.unsplash.com/photo-1517089596392-fb9a9033e05b?auto=format&fit=crop&w=800&q=80"
                  alt="Dollard-des-Ormeaux"
                  className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-[#1D1D1B]/80 to-transparent" />
                <div className="absolute bottom-4 left-4 right-4 text-white">
                  <p className="text-sm text-[#FFD537] font-medium">Dollard-des-Ormeaux, QC</p>
                  <h3 className="font-heading font-semibold text-lg">Diagnostics et gestion des grands volumes de ruissellement</h3>
                </div>
              </div>
            </Card>
          </div>

          <div className="text-center mt-10">
            <Link to="/projets">
              <Button variant="outline">
                Voir tous nos projets
                <ArrowRight className="w-4 h-4 ml-2" />
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Quote Section */}
      <section 
        className="py-16"
        style={{ background: 'linear-gradient(135deg, rgba(255,213,55,0.1) 0%, rgba(249,180,56,0.1) 100%)' }}
      >
        <div className="container-app">
          <div className="max-w-3xl mx-auto text-center">
            <Quote className="w-12 h-12 text-[#FFD537] mx-auto mb-6" />
            <blockquote className="text-xl sm:text-2xl text-[#1D1D1B] font-medium italic mb-6 leading-relaxed">
              « En ingénierie, nous détenons le pouvoir de transformer les idées visionnaires en réalités concrètes. C'est par la collaboration que naissent les projets durables et porteurs d'avenir. »
            </blockquote>
            <p className="text-[#F9B438] font-semibold">— L'ÉQUIPE PEY</p>
          </div>
        </div>
      </section>

      {/* Partners Section */}
      <section className="py-16 bg-white">
        <div className="container-app">
          <div className="text-center mb-10">
            <p className="text-[#F9B438] font-semibold mb-2">NOS PARTENAIRES</p>
            <h2 className="font-heading text-2xl font-bold text-[#1D1D1B]">
              Nos collaborateurs dans le paysage de l'ingénierie
            </h2>
          </div>
          <div className="flex flex-wrap justify-center gap-8 items-center">
            {partners.map((partner, index) => (
              <div 
                key={index}
                className="px-6 py-3 bg-neutral-50 rounded-lg text-neutral-600 font-medium"
              >
                {partner}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-[#1D1D1B] py-16">
        <div className="container-app text-center">
          <h2 className="font-heading text-2xl sm:text-3xl font-bold text-white mb-4">
            Prêt à démarrer votre projet?
          </h2>
          <p className="text-white/60 mb-8 max-w-xl mx-auto">
            Contactez notre équipe pour discuter de vos besoins en gestion des eaux et infrastructures durables.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link to="/contact">
              <Button size="lg" className="w-full sm:w-auto">
                Nous contacter
              </Button>
            </Link>
            <a href="tel:+15145551234">
              <Button 
                size="lg" 
                variant="outline-light" 
                className="w-full sm:w-auto"
              >
                <Phone className="w-4 h-4 mr-2" />
                Appelez-nous
              </Button>
            </a>
          </div>
        </div>
      </section>

      {/* Client Portal Banner */}
      <section className="bg-neutral-100 py-12">
        <div className="container-app">
          <Card className="p-6 md:p-8">
            <div className="flex flex-col md:flex-row items-center justify-between gap-6">
              <div>
                <h3 className="font-heading text-xl font-semibold text-[#1D1D1B] mb-2">
                  Vous êtes déjà client?
                </h3>
                <p className="text-neutral-600">
                  Accédez à votre espace sécurisé pour consulter vos projets et documents.
                </p>
              </div>
              <Link to="/connexion">
                <Button className="whitespace-nowrap" data-testid="portal-access-btn">
                  Accéder à l'espace client
                  <ArrowRight className="w-4 h-4 ml-2" />
                </Button>
              </Link>
            </div>
          </Card>
        </div>
      </section>
    </div>
  );
};

export default HomePage;
