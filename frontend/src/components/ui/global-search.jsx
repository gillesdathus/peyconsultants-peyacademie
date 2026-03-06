import React, { useState, useEffect, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Input } from './input';
import { Button } from './button';
import { 
  Search, 
  X, 
  FileText, 
  FolderOpen, 
  Users, 
  MessageSquare,
  Loader2,
  Command
} from 'lucide-react';
import { filesAPI, projectsAPI, clientsAPI } from '../../lib/api';

const GlobalSearch = ({ isOpen, onClose }) => {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState({ files: [], projects: [], clients: [] });
  const [loading, setLoading] = useState(false);
  const [selectedIndex, setSelectedIndex] = useState(0);
  const inputRef = useRef(null);
  const navigate = useNavigate();

  useEffect(() => {
    if (isOpen && inputRef.current) {
      inputRef.current.focus();
    }
  }, [isOpen]);

  useEffect(() => {
    const handleKeyDown = (e) => {
      if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        if (isOpen) {
          onClose();
        }
      }
      if (e.key === 'Escape' && isOpen) {
        onClose();
      }
    };
    
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, onClose]);

  useEffect(() => {
    if (!query.trim()) {
      setResults({ files: [], projects: [], clients: [] });
      return;
    }

    const searchTimeout = setTimeout(async () => {
      setLoading(true);
      try {
        const [filesRes, projectsRes, clientsRes] = await Promise.all([
          filesAPI.search(query).catch(() => ({ data: [] })),
          projectsAPI.getAll().catch(() => ({ data: [] })),
          clientsAPI.getAll().catch(() => ({ data: [] })),
        ]);

        const filteredProjects = projectsRes.data.filter(p => 
          p.nom.toLowerCase().includes(query.toLowerCase()) ||
          p.description?.toLowerCase().includes(query.toLowerCase())
        ).slice(0, 5);

        const filteredClients = clientsRes.data.filter(c =>
          c.nom_entreprise.toLowerCase().includes(query.toLowerCase()) ||
          c.personne_contact?.toLowerCase().includes(query.toLowerCase())
        ).slice(0, 5);

        setResults({
          files: filesRes.data?.slice(0, 5) || [],
          projects: filteredProjects,
          clients: filteredClients,
        });
      } catch (error) {
        console.error('Search error:', error);
      } finally {
        setLoading(false);
      }
    }, 300);

    return () => clearTimeout(searchTimeout);
  }, [query]);

  const allResults = [
    ...results.files.map(f => ({ type: 'file', data: f })),
    ...results.projects.map(p => ({ type: 'project', data: p })),
    ...results.clients.map(c => ({ type: 'client', data: c })),
  ];

  const handleSelect = (item) => {
    switch (item.type) {
      case 'file':
        navigate(`/portail/projets/${item.data.project_id}`);
        break;
      case 'project':
        navigate(`/portail/projets/${item.data.id}`);
        break;
      case 'client':
        navigate(`/portail/clients/${item.data.id}`);
        break;
    }
    onClose();
    setQuery('');
  };

  const handleKeyDown = (e) => {
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      setSelectedIndex(prev => Math.min(prev + 1, allResults.length - 1));
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      setSelectedIndex(prev => Math.max(prev - 1, 0));
    } else if (e.key === 'Enter' && allResults[selectedIndex]) {
      handleSelect(allResults[selectedIndex]);
    }
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-start justify-center pt-[15vh]">
      {/* Backdrop */}
      <div 
        className="absolute inset-0 bg-black/50 backdrop-blur-sm"
        onClick={onClose}
      />
      
      {/* Search Modal */}
      <div className="relative w-full max-w-xl mx-4 bg-white dark:bg-slate-900 rounded-xl shadow-2xl border border-slate-200 dark:border-slate-700 overflow-hidden">
        {/* Search Input */}
        <div className="flex items-center gap-3 p-4 border-b border-slate-200 dark:border-slate-700">
          <Search className="w-5 h-5 text-slate-400" />
          <Input
            ref={inputRef}
            type="text"
            placeholder="Rechercher fichiers, projets, clients..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={handleKeyDown}
            className="flex-1 border-0 shadow-none focus-visible:ring-0 text-lg"
          />
          {loading ? (
            <Loader2 className="w-5 h-5 text-slate-400 animate-spin" />
          ) : query && (
            <Button variant="ghost" size="sm" onClick={() => setQuery('')}>
              <X className="w-4 h-4" />
            </Button>
          )}
        </div>

        {/* Results */}
        <div className="max-h-[400px] overflow-y-auto">
          {query && !loading && allResults.length === 0 && (
            <div className="p-8 text-center text-slate-500">
              <Search className="w-12 h-12 mx-auto mb-3 text-slate-300" />
              <p>Aucun résultat pour "{query}"</p>
            </div>
          )}

          {results.files.length > 0 && (
            <div className="p-2">
              <p className="px-3 py-2 text-xs font-semibold text-slate-500 uppercase">Fichiers</p>
              {results.files.map((file, idx) => (
                <button
                  key={file.id}
                  className={`w-full flex items-center gap-3 px-3 py-2 rounded-lg text-left transition-colors ${
                    selectedIndex === idx ? 'bg-primary/10 text-primary' : 'hover:bg-slate-100 dark:hover:bg-slate-800'
                  }`}
                  onClick={() => handleSelect({ type: 'file', data: file })}
                >
                  <FileText className="w-4 h-4 text-slate-400" />
                  <div className="flex-1 min-w-0">
                    <p className="font-medium truncate">{file.nom_fichier_original}</p>
                    <p className="text-xs text-slate-500">{file.project_nom}</p>
                  </div>
                </button>
              ))}
            </div>
          )}

          {results.projects.length > 0 && (
            <div className="p-2 border-t border-slate-100 dark:border-slate-800">
              <p className="px-3 py-2 text-xs font-semibold text-slate-500 uppercase">Projets</p>
              {results.projects.map((project, idx) => (
                <button
                  key={project.id}
                  className={`w-full flex items-center gap-3 px-3 py-2 rounded-lg text-left transition-colors ${
                    selectedIndex === results.files.length + idx ? 'bg-primary/10 text-primary' : 'hover:bg-slate-100 dark:hover:bg-slate-800'
                  }`}
                  onClick={() => handleSelect({ type: 'project', data: project })}
                >
                  <FolderOpen className="w-4 h-4 text-slate-400" />
                  <div className="flex-1 min-w-0">
                    <p className="font-medium truncate">{project.nom}</p>
                    <p className="text-xs text-slate-500">{project.client_nom}</p>
                  </div>
                </button>
              ))}
            </div>
          )}

          {results.clients.length > 0 && (
            <div className="p-2 border-t border-slate-100 dark:border-slate-800">
              <p className="px-3 py-2 text-xs font-semibold text-slate-500 uppercase">Clients</p>
              {results.clients.map((client, idx) => (
                <button
                  key={client.id}
                  className={`w-full flex items-center gap-3 px-3 py-2 rounded-lg text-left transition-colors ${
                    selectedIndex === results.files.length + results.projects.length + idx ? 'bg-primary/10 text-primary' : 'hover:bg-slate-100 dark:hover:bg-slate-800'
                  }`}
                  onClick={() => handleSelect({ type: 'client', data: client })}
                >
                  <Users className="w-4 h-4 text-slate-400" />
                  <div className="flex-1 min-w-0">
                    <p className="font-medium truncate">{client.nom_entreprise}</p>
                    <p className="text-xs text-slate-500">{client.personne_contact}</p>
                  </div>
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Footer */}
        <div className="flex items-center justify-between px-4 py-3 border-t border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800/50 text-xs text-slate-500">
          <div className="flex items-center gap-4">
            <span className="flex items-center gap-1">
              <kbd className="px-1.5 py-0.5 bg-slate-200 dark:bg-slate-700 rounded">↑↓</kbd>
              naviguer
            </span>
            <span className="flex items-center gap-1">
              <kbd className="px-1.5 py-0.5 bg-slate-200 dark:bg-slate-700 rounded">↵</kbd>
              sélectionner
            </span>
          </div>
          <span className="flex items-center gap-1">
            <kbd className="px-1.5 py-0.5 bg-slate-200 dark:bg-slate-700 rounded">esc</kbd>
            fermer
          </span>
        </div>
      </div>
    </div>
  );
};

// Search button component for header
const SearchButton = ({ onClick }) => {
  return (
    <button
      onClick={onClick}
      className="flex items-center gap-2 px-3 py-1.5 text-sm text-slate-500 bg-slate-100 dark:bg-slate-800 hover:bg-slate-200 dark:hover:bg-slate-700 rounded-lg transition-colors"
    >
      <Search className="w-4 h-4" />
      <span className="hidden sm:inline">Rechercher...</span>
      <kbd className="hidden sm:inline-flex items-center gap-0.5 px-1.5 py-0.5 text-xs bg-slate-200 dark:bg-slate-700 rounded">
        <Command className="w-3 h-3" />K
      </kbd>
    </button>
  );
};

export { GlobalSearch, SearchButton };
