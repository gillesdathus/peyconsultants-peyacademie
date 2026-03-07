import React, { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { Button } from '../../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../../components/ui/card';
import { Badge } from '../../components/ui/badge';
import { Input } from '../../components/ui/input';
import { Label } from '../../components/ui/label';
import { Textarea } from '../../components/ui/textarea';
import { academyPublicAPI } from '../../lib/academyApi';
import { toast } from 'sonner';
import {
  ArrowLeft, Clock, Users, MapPin, Monitor, Loader2,
  BookOpen, GraduationCap, Target, ChevronRight, CheckCircle,
  DollarSign, Globe, CreditCard, Send,
} from 'lucide-react';

const modeLabel = { presentiel: 'Presentiel', distance: 'A distance', hybride: 'Hybride' };

const TrainingDetailPage = () => {
  const { slug } = useParams();
  const navigate = useNavigate();
  const [training, setTraining] = useState(null);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [form, setForm] = useState({
    name: '', email: '', phone: '', company: '', job_title: '',
    num_participants: 1, preferred_mode: '', preferred_dates: '', comments: '',
  });

  useEffect(() => {
    academyPublicAPI.getTraining(slug)
      .then(res => setTraining(res.data))
      .catch(() => navigate('/academie'))
      .finally(() => setLoading(false));
  }, [slug, navigate]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!form.name || !form.email) { toast.error('Nom et courriel requis'); return; }
    setSubmitting(true);
    try {
      const res = await academyPublicAPI.register({ ...form, training_id: training.id });
      if (res.data.checkout_url) {
        window.location.href = res.data.checkout_url;
      } else {
        toast.success(res.data.message || 'Inscription enregistree!');
        setShowForm(false);
      }
    } catch (err) {
      toast.error(err.response?.data?.detail || "Erreur lors de l'inscription");
    } finally { setSubmitting(false); }
  };

  if (loading) return <div className="min-h-screen flex items-center justify-center"><Loader2 className="w-8 h-8 animate-spin text-[#F9B438]" /></div>;
  if (!training) return null;

  const price = training.promo_price || training.price;

  return (
    <div data-testid="training-detail-page">
      {/* Hero */}
      <section className="relative bg-[#1D1D1B] py-16 lg:py-20">
        <div className="absolute inset-0 opacity-15" style={{backgroundImage:`url("${training.image_url}")`,backgroundSize:'cover',backgroundPosition:'center'}} />
        <div className="absolute inset-0 bg-gradient-to-r from-[#1D1D1B] via-[#1D1D1B]/95 to-[#1D1D1B]/70" />
        <div className="container-app relative z-10">
          <Link to="/academie" className="inline-flex items-center gap-2 text-white/60 hover:text-[#FFD537] mb-6 transition-colors">
            <ArrowLeft className="w-4 h-4" /> Retour au catalogue
          </Link>
          <div className="grid lg:grid-cols-3 gap-8">
            <div className="lg:col-span-2">
              {training.category_name && <Badge className="mb-3 text-[#1D1D1B]" style={{background:'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)'}}>{training.category_name}</Badge>}
              <h1 className="font-heading text-3xl sm:text-4xl font-bold text-white mb-4">{training.title}</h1>
              <p className="text-xl text-white/70 mb-6">{training.short_description}</p>
              <div className="flex flex-wrap gap-4 text-sm text-white/60">
                {training.duration && <span className="flex items-center gap-1"><Clock className="w-4 h-4" />{training.duration}</span>}
                <span className="flex items-center gap-1"><MapPin className="w-4 h-4" />{modeLabel[training.mode]}</span>
                {training.language && <span className="flex items-center gap-1"><Globe className="w-4 h-4" />{training.language}</span>}
              </div>
            </div>
            <Card className="bg-white/10 backdrop-blur-md border-white/20">
              <CardContent className="p-6 text-center">
                <div className="mb-4">
                  {training.promo_price ? (
                    <><p className="text-4xl font-bold text-[#FFD537]">{training.promo_price.toFixed(0)} $</p><p className="text-white/40 line-through">{training.price.toFixed(0)} $</p></>
                  ) : training.price > 0 ? (
                    <p className="text-4xl font-bold text-[#FFD537]">{training.price.toFixed(0)} $</p>
                  ) : (
                    <p className="text-4xl font-bold text-green-400">Gratuit</p>
                  )}
                  <p className="text-white/50 text-sm mt-1">par participant</p>
                </div>
                <Button size="lg" className="w-full mb-3" onClick={() => setShowForm(true)} data-testid="inscription-btn">
                  <GraduationCap className="w-4 h-4 mr-2" />S'inscrire maintenant
                </Button>
                <p className="text-white/40 text-xs flex items-center justify-center gap-1"><CreditCard className="w-3 h-3" />Paiement securise via Stripe</p>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* Content */}
      <section className="section-padding bg-white">
        <div className="container-app">
          <div className="grid lg:grid-cols-3 gap-10">
            <div className="lg:col-span-2 space-y-10">
              {/* Description */}
              {training.full_description && (
                <div><h2 className="font-heading text-2xl font-bold text-[#1D1D1B] mb-4 section-header">Description</h2><div className="mt-8 text-neutral-600 leading-relaxed whitespace-pre-line">{training.full_description}</div></div>
              )}
              {/* Objectives */}
              {training.objectives?.length > 0 && (
                <div>
                  <h2 className="font-heading text-2xl font-bold text-[#1D1D1B] mb-4 section-header">Objectifs</h2>
                  <ul className="mt-8 space-y-3">
                    {training.objectives.map((obj, i) => (
                      <li key={i} className="flex items-start gap-3"><CheckCircle className="w-5 h-5 text-[#F9B438] mt-0.5 flex-shrink-0" /><span className="text-neutral-700">{obj}</span></li>
                    ))}
                  </ul>
                </div>
              )}
              {/* Outline */}
              {training.outline?.length > 0 && (
                <div>
                  <h2 className="font-heading text-2xl font-bold text-[#1D1D1B] mb-4 section-header">Programme</h2>
                  <div className="mt-8 space-y-4">
                    {training.outline.map((section, i) => (
                      <Card key={i}><CardContent className="p-5">
                        <h3 className="font-semibold text-[#1D1D1B] mb-3 flex items-center gap-2"><span className="w-7 h-7 rounded-full flex items-center justify-center text-sm font-bold text-[#1D1D1B]" style={{background:'linear-gradient(135deg, #FFD537 0%, #F9B438 100%)'}}>{i+1}</span>{section.title}</h3>
                        {section.items?.length > 0 && <ul className="space-y-2 ml-9">{section.items.map((item, j) => <li key={j} className="flex items-center gap-2 text-sm text-neutral-600"><ChevronRight className="w-3 h-3 text-[#F9B438]" />{item.title}</li>)}</ul>}
                      </CardContent></Card>
                    ))}
                  </div>
                </div>
              )}
            </div>
            {/* Sidebar */}
            <div className="space-y-6">
              {training.target_audience && (
                <Card><CardHeader><CardTitle className="text-sm flex items-center gap-2"><Users className="w-4 h-4 text-[#F9B438]" />Public cible</CardTitle></CardHeader><CardContent><p className="text-sm text-neutral-600">{training.target_audience}</p></CardContent></Card>
              )}
              {training.prerequisites && (
                <Card><CardHeader><CardTitle className="text-sm flex items-center gap-2"><BookOpen className="w-4 h-4 text-[#F9B438]" />Prerequis</CardTitle></CardHeader><CardContent><p className="text-sm text-neutral-600">{training.prerequisites}</p></CardContent></Card>
              )}
              {/* Instructors */}
              {training.instructors?.length > 0 && (
                <Card><CardHeader><CardTitle className="text-sm">Formateurs</CardTitle></CardHeader><CardContent className="space-y-3">
                  {training.instructors.map(inst => (
                    <div key={inst.id} className="flex items-center gap-3">
                      {inst.photo_url ? <img src={inst.photo_url} alt={inst.name} className="w-10 h-10 rounded-full object-cover" /> : <div className="w-10 h-10 rounded-full bg-neutral-100 flex items-center justify-center"><Users className="w-5 h-5 text-neutral-400" /></div>}
                      <div><p className="text-sm font-medium text-[#1D1D1B]">{inst.name}</p>{inst.title && <p className="text-xs text-neutral-500">{inst.title}</p>}</div>
                    </div>
                  ))}
                </CardContent></Card>
              )}
              <Button size="lg" className="w-full" onClick={() => setShowForm(true)} data-testid="sidebar-inscription-btn">S'inscrire</Button>
            </div>
          </div>
        </div>
      </section>

      {/* Registration Form Modal */}
      {showForm && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          <div className="absolute inset-0 bg-black/60 backdrop-blur-sm" onClick={() => setShowForm(false)} />
          <Card className="relative w-full max-w-lg max-h-[90vh] overflow-y-auto z-10">
            <CardHeader>
              <CardTitle className="font-heading text-xl">Inscription - {training.title}</CardTitle>
              <p className="text-sm text-neutral-500">{price > 0 ? `${price.toFixed(0)} $ CAD par participant` : 'Gratuit'}</p>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleSubmit} className="space-y-4">
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-1"><Label>Nom complet *</Label><Input value={form.name} onChange={e => setForm({...form, name: e.target.value})} required data-testid="reg-name" /></div>
                  <div className="space-y-1"><Label>Courriel *</Label><Input type="email" value={form.email} onChange={e => setForm({...form, email: e.target.value})} required data-testid="reg-email" /></div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-1"><Label>Telephone</Label><Input value={form.phone} onChange={e => setForm({...form, phone: e.target.value})} data-testid="reg-phone" /></div>
                  <div className="space-y-1"><Label>Entreprise</Label><Input value={form.company} onChange={e => setForm({...form, company: e.target.value})} data-testid="reg-company" /></div>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div className="space-y-1"><Label>Poste</Label><Input value={form.job_title} onChange={e => setForm({...form, job_title: e.target.value})} /></div>
                  <div className="space-y-1"><Label>Nb participants</Label><Input type="number" min={1} value={form.num_participants} onChange={e => setForm({...form, num_participants: parseInt(e.target.value)||1})} data-testid="reg-participants" /></div>
                </div>
                <div className="space-y-1">
                  <Label>Mode prefere</Label>
                  <select className="w-full h-10 px-3 rounded-md border border-input bg-background text-sm" value={form.preferred_mode} onChange={e => setForm({...form, preferred_mode: e.target.value})}>
                    <option value="">-- Selectionner --</option>
                    <option value="presentiel">Presentiel</option>
                    <option value="distance">A distance</option>
                    <option value="hybride">Hybride</option>
                  </select>
                </div>
                <div className="space-y-1"><Label>Dates preferees</Label><Input value={form.preferred_dates} onChange={e => setForm({...form, preferred_dates: e.target.value})} placeholder="Ex: Mars 2026" /></div>
                <div className="space-y-1"><Label>Commentaires</Label><Textarea value={form.comments} onChange={e => setForm({...form, comments: e.target.value})} rows={3} /></div>
                {price > 0 && form.num_participants > 0 && (
                  <div className="p-3 rounded-lg" style={{background:'linear-gradient(135deg, rgba(255,213,55,0.1) 0%, rgba(249,180,56,0.1) 100%)'}}>
                    <p className="text-sm font-medium text-[#1D1D1B]">Total: <span className="text-lg font-bold">{(price * form.num_participants).toFixed(0)} $ CAD</span></p>
                    <p className="text-xs text-neutral-500">{form.num_participants} participant(s) x {price.toFixed(0)} $</p>
                  </div>
                )}
                <div className="flex gap-3 pt-2">
                  <Button type="button" variant="outline" onClick={() => setShowForm(false)} className="flex-1">Annuler</Button>
                  <Button type="submit" disabled={submitting} className="flex-1" data-testid="reg-submit">
                    {submitting ? <Loader2 className="w-4 h-4 animate-spin mr-2" /> : <Send className="w-4 h-4 mr-2" />}
                    {price > 0 ? 'Payer et s\'inscrire' : 'S\'inscrire'}
                  </Button>
                </div>
              </form>
            </CardContent>
          </Card>
        </div>
      )}
    </div>
  );
};

export default TrainingDetailPage;
