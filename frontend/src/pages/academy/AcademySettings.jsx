import React, { useState, useEffect } from 'react';
import { academyAdminAPI } from '../../lib/academyApi';
import { Button } from '../../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../../components/ui/card';
import { Input } from '../../components/ui/input';
import { Label } from '../../components/ui/label';
import { Textarea } from '../../components/ui/textarea';
import { Badge } from '../../components/ui/badge';
import { toast } from 'sonner';
import { Loader2, Save, CreditCard, Globe, Mail } from 'lucide-react';
import ImagePicker from '../../components/cms/ImagePicker';

const AcademySettings = () => {
  const [settings, setSettings] = useState(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [tab, setTab] = useState('general');

  useEffect(() => { academyAdminAPI.getSettings().then(r => setSettings(r.data)).catch(()=>{}).finally(() => setLoading(false)); }, []);

  const handleSave = async () => {
    setSaving(true);
    try { await academyAdminAPI.updateSettings(settings); toast.success('Parametres enregistres'); }
    catch(e) { toast.error('Erreur'); }
    finally { setSaving(false); }
  };

  if (loading || !settings) return <div className="p-8 flex justify-center"><Loader2 className="w-8 h-8 animate-spin text-[#F9B438]" /></div>;

  const tabs = [
    { id: 'general', label: 'General', icon: Globe },
    { id: 'stripe', label: 'Stripe', icon: CreditCard },
    { id: 'emails', label: 'Emails', icon: Mail },
  ];

  return (
    <div className="p-6 lg:p-8" data-testid="academy-settings-admin">
      <div className="flex items-center justify-between mb-6">
        <div><h1 className="font-heading text-2xl font-bold text-[#1D1D1B]">Parametres</h1><p className="text-neutral-500 text-sm">Configuration de PEY aCADemie</p></div>
        <Button onClick={handleSave} disabled={saving} data-testid="save-settings-btn">
          {saving ? <Loader2 className="w-4 h-4 animate-spin mr-2" /> : <Save className="w-4 h-4 mr-2" />}Enregistrer
        </Button>
      </div>
      <div className="flex gap-2 mb-6">
        {tabs.map(t => <Button key={t.id} variant={tab === t.id ? 'default' : 'outline'} size="sm" onClick={() => setTab(t.id)}><t.icon className="w-4 h-4 mr-1" />{t.label}</Button>)}
      </div>

      {tab === 'general' && (
        <Card><CardContent className="p-6 space-y-4">
          <div><Label>Titre de l'academie</Label><Input value={settings.intro_title || ''} onChange={e => setSettings({...settings, intro_title: e.target.value})} /></div>
          <div><Label>Sous-titre hero</Label><Input value={settings.hero_subtitle || ''} onChange={e => setSettings({...settings, hero_subtitle: e.target.value})} /></div>
          <div><Label>Texte d'introduction</Label><Textarea value={settings.intro_text || ''} onChange={e => setSettings({...settings, intro_text: e.target.value})} rows={6} /></div>
          <ImagePicker value={settings.hero_image_url || ''} onChange={url => setSettings({...settings, hero_image_url: url})} folder="formations" label="Image hero" />
          <div><Label>Texte CTA</Label><Input value={settings.cta_text || ''} onChange={e => setSettings({...settings, cta_text: e.target.value})} /></div>
          <div className="grid grid-cols-2 gap-4">
            <div><Label>Section entreprises - Titre</Label><Input value={settings.enterprise_section_title || ''} onChange={e => setSettings({...settings, enterprise_section_title: e.target.value})} /></div>
          </div>
          <div><Label>Section entreprises - Texte</Label><Textarea value={settings.enterprise_section_text || ''} onChange={e => setSettings({...settings, enterprise_section_text: e.target.value})} rows={3} /></div>
        </CardContent></Card>
      )}

      {tab === 'stripe' && (
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2"><CreditCard className="w-5 h-5 text-[#F9B438]" />Parametres de paiement Stripe</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="p-3 rounded-lg bg-yellow-50 border border-yellow-200 text-sm text-yellow-700">
              Les cles Stripe sont sensibles. En mode test, utilisez vos cles test (pk_test_... / sk_test_...). En production, utilisez vos cles live.
            </div>
            <div>
              <Label>Mode</Label>
              <select className="w-full h-10 px-3 rounded-md border bg-background text-sm" value={settings.stripe_settings?.mode || 'test'} onChange={e => setSettings({...settings, stripe_settings: {...(settings.stripe_settings||{}), mode: e.target.value}})}>
                <option value="test">Test</option><option value="production">Production</option>
              </select>
            </div>
            <Badge className={settings.stripe_settings?.mode === 'production' ? 'bg-green-100 text-green-700' : 'bg-yellow-100 text-yellow-700'}>
              Mode: {settings.stripe_settings?.mode === 'production' ? 'Production' : 'Test'}
            </Badge>
            <div><Label>Publishable Key</Label><Input value={settings.stripe_settings?.publishable_key || ''} onChange={e => setSettings({...settings, stripe_settings: {...(settings.stripe_settings||{}), publishable_key: e.target.value}})} placeholder="pk_test_..." /></div>
            <div><Label>Secret Key</Label><Input type="password" value={settings.stripe_settings?.secret_key || ''} onChange={e => setSettings({...settings, stripe_settings: {...(settings.stripe_settings||{}), secret_key: e.target.value}})} placeholder="sk_test_..." /></div>
            <div><Label>Webhook Secret</Label><Input type="password" value={settings.stripe_settings?.webhook_secret || ''} onChange={e => setSettings({...settings, stripe_settings: {...(settings.stripe_settings||{}), webhook_secret: e.target.value}})} placeholder="whsec_..." /></div>
          </CardContent>
        </Card>
      )}

      {tab === 'emails' && (
        <Card><CardContent className="p-6 space-y-4">
          <div><Label>Courriel de notification</Label><Input type="email" value={settings.notification_email || ''} onChange={e => setSettings({...settings, notification_email: e.target.value})} placeholder="academie@peyconsultants.ca" /></div>
          <p className="text-sm text-neutral-500">Les notifications d'inscription seront envoyees a cette adresse.</p>
        </CardContent></Card>
      )}
    </div>
  );
};

export default AcademySettings;
