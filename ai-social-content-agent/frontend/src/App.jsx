import React, { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route, Link, useNavigate } from 'react-router-dom'
import { motion, AnimatePresence } from 'framer-motion'
import { Sparkles, UploadCloud, LayoutDashboard, Settings, CheckCircle, Edit3, X, Image as ImageIcon, Send, Save, Loader2, FileText, Paperclip, Briefcase, Hash, Users, BookOpen, HelpCircle, Download, ExternalLink } from 'lucide-react'

const API_BASE_URL = import.meta.env.VITE_API_URL ?? (import.meta.env.DEV ? 'http://127.0.0.1:8000' : '');

// Mock Data for Review
const MOCK_TEXT_REVIEW = {
  linkedin: "Excited to share our latest milestone! Building robust systems is what we do best. #development",
  twitter: "Shipping fast and breaking nothing. Our new release is out! ??",
  facebook: "Community update: We just hit a new milestone and couldn't have done it without you all!"
};

const Dashboard = () => (
  <motion.div initial={{opacity:0, y:20}} animate={{opacity:1, y:0}} className="glass-panel p-10 max-w-4xl mx-auto mt-10">
    <h1 className="text-4xl font-bold mb-4">Welcome to Your AI Agent</h1>
    <p className="text-gray-300 text-lg mb-8">Your intelligent social media command center.</p>
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
      <Link to="/generate" className="glass-panel p-8 hover:border-brand-primary transition cursor-pointer flex flex-col items-center justify-center text-center group">
        <Sparkles className="w-16 h-16 text-brand-primary mb-4 group-hover:scale-110 transition" />
        <h2 className="text-2xl font-semibold">Generate Post</h2>
        <p className="text-gray-400 mt-2">Let AI craft your story and visuals.</p>
      </Link>
      <Link to="/upload" className="glass-panel p-8 hover:border-brand-accent transition cursor-pointer flex flex-col items-center justify-center text-center group">
        <UploadCloud className="w-16 h-16 text-brand-accent mb-4 group-hover:scale-110 transition" />
        <h2 className="text-2xl font-semibold">Upload Content</h2>
        <p className="text-gray-400 mt-2">Publish your ready-made assets.</p>
      </Link>
    </div>
  </motion.div>
)

const GeneratePost = () => {
  const navigate = useNavigate();
  const [files, setFiles] = useState([]);
  const [linkedinFormat, setLinkedinFormat] = useState("image");

  const handleFileDrop = (e) => {
    e.preventDefault();
    if (e.dataTransfer.files) {
      setFiles([...files, ...Array.from(e.dataTransfer.files)]);
    }
  };

  return (
    <motion.div initial={{opacity:0, y:20}} animate={{opacity:1, y:0}} className="glass-panel p-10 max-w-2xl mx-auto mt-10">
      <h1 className="text-3xl font-bold mb-6 text-brand-primary">Generate a New Post</h1>
      <textarea id="idea-input" className="w-full bg-white/5 border border-white/10 rounded-xl p-4 text-white focus:outline-none focus:border-brand-primary h-32 mb-4" placeholder="What's the idea? e.g. Just launched our new authentication service..."></textarea>
      
      {/* Materials Upload Section */}
      <h3 className="text-lg font-semibold mb-2 flex items-center gap-2"><Paperclip className="w-5 h-5"/> Attach Materials (Optional)</h3>
      <p className="text-sm text-gray-400 mb-3">Upload images, documents, or notes for the AI to reference.</p>
      <div 
        onDragOver={(e) => e.preventDefault()} 
        onDrop={handleFileDrop}
        className="w-full bg-white/5 border border-dashed border-white/20 hover:border-brand-accent transition rounded-xl p-6 flex flex-col items-center justify-center cursor-pointer mb-6"
      >
        <UploadCloud className="w-8 h-8 text-gray-400 mb-2" />
        <span className="text-sm text-gray-300">Drag & drop files here or click to browse</span>
      </div>
      
      {files.length > 0 && (
        <div className="flex gap-3 flex-wrap mb-6">
          {files.map((f, i) => (
            <div key={i} className="flex items-center gap-2 bg-brand-dark px-3 py-1 rounded-full border border-white/10 text-sm">
              <FileText className="w-4 h-4 text-brand-primary"/>
              <span className="truncate max-w-[150px]">{f.name}</span>
              <X className="w-4 h-4 text-red-400 cursor-pointer hover:text-red-300" onClick={() => setFiles(files.filter((_, idx) => idx !== i))}/>
            </div>
          ))}
        </div>
      )}

      <h3 className="text-xl font-semibold mb-3">Target Platforms</h3>
      <div className="flex flex-wrap gap-4 mb-6">
        {['LinkedIn', 'Twitter', 'Facebook', 'Instagram', 'Threads'].map(plat => (
           <label key={plat} className="flex items-center gap-2 bg-white/5 px-4 py-2.5 rounded-lg cursor-pointer hover:bg-white/10 border border-white/10 hover:border-brand-primary transition">
             <input type="checkbox" defaultChecked value={plat} className="accent-brand-primary platform-checkbox" />
             <span className="font-medium">{plat}</span>
           </label>
        ))}
      </div>
      
      <div className="mb-8">
         <h4 className="text-sm font-medium text-gray-300 mb-2">LinkedIn Post Format</h4>
         <div className="flex gap-4">
           <label className="flex items-center gap-2 cursor-pointer">
             <input type="radio" name="li_format" value="image" checked={linkedinFormat === 'image'} onChange={(e) => setLinkedinFormat(e.target.value)} className="accent-brand-primary" />
             Single Image
           </label>
           <label className="flex items-center gap-2 cursor-pointer">
             <input type="radio" name="li_format" value="carousel" checked={linkedinFormat === 'carousel'} onChange={(e) => setLinkedinFormat(e.target.value)} className="accent-brand-primary" />
             PDF Carousel (Multi-slide)
           </label>
         </div>
      </div>

      <button onClick={async () => {
        try {
          const platforms = [];
          document.querySelectorAll('.platform-checkbox').forEach(cb => {
            if (cb.checked) platforms.push(cb.value.toLowerCase());
          });
          const idea = document.getElementById('idea-input').value;
          
          const res = await fetch(`${API_BASE_URL}/api/posts/generate`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ idea, target_platforms: platforms, uploaded_content: [], linkedin_format: linkedinFormat })
          });
          const data = await res.json();
          window.generatedTextContext = data.generated_text; // Simple hack for now
          navigate('/review-text');
        } catch (e) {
          console.error(e);
          alert("Failed to connect to backend API!");
        }
      }} className="btn-primary w-full flex justify-center items-center gap-2"><Sparkles className="w-5 h-5"/> Generate Magic</button>
    </motion.div>
  )
}

const UploadPost = () => (
  <motion.div initial={{opacity:0, y:20}} animate={{opacity:1, y:0}} className="glass-panel p-10 max-w-2xl mx-auto mt-10">
    <h1 className="text-3xl font-bold mb-6 text-brand-accent">Upload Finished Content</h1>
    <p className="text-gray-300 mb-6">Have a finished graphic, PDF carousel, or video? Upload it here to publish it directly.</p>
    <div className="border-2 border-dashed border-white/20 rounded-xl p-16 text-center hover:border-brand-accent transition cursor-pointer">
      <UploadCloud className="w-12 h-12 mx-auto text-gray-400 mb-4" />
      <p className="text-gray-300">Drag & drop your finished assets here</p>
    </div>
  </motion.div>
)

const ReviewText = () => {
  const navigate = useNavigate();
  const [feedback, setFeedback] = useState("");
  const [texts, setTexts] = useState(window.generatedTextContext || {});
  const [isRegenrating, setIsRegenerating] = useState(false);

  // Always sync from window on mount (in case navigated back)
  React.useEffect(() => {
    if (window.generatedTextContext) setTexts(window.generatedTextContext);
  }, []);

  return (
    <motion.div initial={{opacity:0, y:20}} animate={{opacity:1, y:0}} className="glass-panel p-8 max-w-4xl mx-auto mt-10">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold text-brand-primary">Review Generated Text</h1>
        <span className="bg-orange-500/20 text-brand-accent px-3 py-1 rounded-full text-sm font-medium border border-brand-accent/30">Awaiting Approval</span>
      </div>

      {Object.keys(texts).length === 0 ? (
        <div className="text-center py-16 text-gray-500">
          <FileText className="w-12 h-12 mx-auto mb-4 opacity-30"/>
          <p>No generated text found. Please go back and generate a post first.</p>
        </div>
      ) : (
        <div className="space-y-6 mb-8">
          {Object.entries(texts).map(([platform, text]) => (
            <div key={platform} className="bg-white/5 p-6 rounded-xl border border-white/10 relative group">
              <div className="absolute top-0 right-0 bg-brand-secondary px-3 py-1 rounded-bl-xl rounded-tr-xl text-xs font-bold uppercase tracking-wider text-gray-400 border-b border-l border-white/10 group-hover:border-brand-primary transition flex items-center gap-2">
                {platform === 'linkedin' && <Briefcase className="w-3 h-3" />}
                {platform === 'twitter' && <Hash className="w-3 h-3" />}
                {platform === 'facebook' && <Users className="w-3 h-3" />}
                {platform}
              </div>
              <p className="text-lg leading-relaxed text-gray-200 mt-4 pt-2">{text}</p>
            </div>
          ))}
        </div>
      )}

      <div className="bg-brand-dark/50 p-6 rounded-xl border border-white/5 mb-8">
        <h3 className="font-medium text-gray-300 mb-2 flex items-center gap-2"><Edit3 className="w-4 h-4"/> Request Changes</h3>
        <textarea 
          value={feedback}
          onChange={(e) => setFeedback(e.target.value)}
          className="w-full bg-white/5 border border-white/10 rounded-lg p-3 text-white focus:outline-none focus:border-brand-accent h-20" 
          placeholder="e.g. Make the Twitter post more exciting and mention the specific bug fix..."
        ></textarea>
        {feedback && (
          <button disabled={isRegenrating} onClick={async () => {
            setIsRegenerating(true);
            try {
              const res = await fetch(`${API_BASE_URL}/api/posts/mock_post_123/review-text`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ feedback })
              });
              const data = await res.json();
              if (data.generated_text) {
                window.generatedTextContext = data.generated_text;
                setTexts(data.generated_text);
                setFeedback("");
              }
            } catch(e) { alert("Failed to send feedback."); }
            setIsRegenerating(false);
          }} className="btn-accent mt-3 text-sm py-2 flex items-center gap-2">
            {isRegenrating ? <Loader2 className="w-4 h-4 animate-spin"/> : <Send className="w-4 h-4"/>}
            {isRegenrating ? "Regenerating..." : "Send to Orchestrator"}
          </button>
        )}
      </div>

      <div className="flex justify-end gap-4 border-t border-white/10 pt-6">
        <button onClick={() => navigate("/")} className="px-6 py-3 rounded-lg text-gray-300 hover:text-white hover:bg-white/5 transition flex items-center gap-2"><X className="w-5 h-5"/> Cancel</button>
        <button onClick={async () => {
          setIsRegenerating(true);
          try {
            const res = await fetch(`${API_BASE_URL}/api/posts/mock_post_123/review-text`, {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ feedback: "" })
            });
            const data = await res.json();
            window.generatedDesignsContext = data.generated_designs;
            navigate('/review-design');
          } catch(e) { console.error(e); alert("Failed to generate designs"); }
          setIsRegenerating(false);
        }} disabled={isRegenrating} className="btn-primary flex items-center gap-2">
          {isRegenrating ? <Loader2 className="w-5 h-5 animate-spin"/> : <CheckCircle className="w-5 h-5"/>}
          {isRegenrating ? "Generating Designs..." : "Approve & Generate Designs"}
        </button>
      </div>
    </motion.div>
  )
}

const ReviewDesign = () => {
  const navigate = useNavigate();
  const [designs, setDesigns] = React.useState(window.generatedDesignsContext || {});
  const [isPublishing, setIsPublishing] = React.useState(false);
  const [publishResult, setPublishResult] = React.useState(null);

  React.useEffect(() => {
    if (window.generatedDesignsContext) setDesigns(window.generatedDesignsContext);
  }, []);

  return (
    <motion.div initial={{opacity:0, y:20}} animate={{opacity:1, y:0}} className="glass-panel p-8 max-w-5xl mx-auto mt-10 relative">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-brand-primary">Review Generated Designs</h1>
        <span className="bg-orange-500/20 text-brand-accent px-3 py-1 rounded-full text-sm font-medium border border-brand-accent/30">Final Approval</span>
      </div>
      
      {Object.keys(designs).length === 0 ? (
        <div className="text-center py-16 text-gray-500">
          <ImageIcon className="w-12 h-12 mx-auto mb-4 opacity-30"/>
          <p>No designs found. Please go back and approve the text first.</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
          {Object.entries(designs).map(([platform, imgUrl]) => (
            <div key={platform} className="bg-white/5 p-4 rounded-xl border border-white/10">
               <h3 className="text-xl font-medium mb-4 capitalize flex items-center gap-2">
                 {platform === 'linkedin' && <Briefcase className="w-5 h-5 text-brand-primary"/>}
                 {platform === 'twitter' && <Hash className="w-5 h-5 text-brand-accent"/>}
                 {platform === 'facebook' && <Users className="w-5 h-5 text-blue-400"/>}
                 {platform}
               </h3>
               <div className="w-full bg-black/30 rounded-lg border border-white/10 overflow-hidden">
                  {imgUrl ? (
                    imgUrl.toLowerCase().endsWith('.pdf') ? (
                      <div className="flex flex-col items-center gap-4 p-4 w-full">
                        <iframe 
                          src={`${imgUrl}#toolbar=0&navpanes=0`} 
                          title={`${platform} Carousel PDF`} 
                          className="w-full h-[550px] rounded-lg bg-black/50 border border-white/10" 
                        />
                        <a 
                          href={imgUrl} 
                          target="_blank" 
                          rel="noreferrer" 
                          className="px-4 py-2 bg-brand-primary hover:bg-brand-secondary text-white rounded-lg text-sm font-medium transition flex items-center gap-2"
                        >
                          <FileText className="w-4 h-4"/> View & Download Multi-Slide Carousel PDF
                        </a>
                      </div>
                    ) : (
                      <div className="flex flex-col">
                        <img src={imgUrl} alt={`${platform} design`} className="w-full h-auto block" />
                        <div className="p-3 bg-black/40 border-t border-white/10 flex justify-end">
                          <a 
                            href={imgUrl} 
                            target="_blank" 
                            rel="noreferrer" 
                            download={`${platform}_design.png`} 
                            className="text-xs text-brand-primary hover:text-brand-accent transition flex items-center gap-1.5 font-medium"
                          >
                            <Download className="w-3.5 h-3.5" /> Download / Open Graphic
                          </a>
                        </div>
                      </div>
                    )
                  ) : (
                    <div className="flex flex-col items-center justify-center gap-2 text-gray-500 w-full min-h-[300px]">
                      <ImageIcon className="w-8 h-8 opacity-40"/>
                      <span className="text-sm">Design not available</span>
                    </div>
                  )}
               </div>
            </div>
          ))}
        </div>
      )}

      <div className="flex justify-end gap-4 border-t border-white/10 pt-6">
        <button onClick={() => navigate("/review-text")} className="px-6 py-3 rounded-lg text-gray-300 hover:text-white hover:bg-white/5 transition flex items-center gap-2"><X className="w-5 h-5"/> Reject</button>
        <button disabled={isPublishing} onClick={async () => {
          setIsPublishing(true);
          try {
            const res = await fetch(`${API_BASE_URL}/api/posts/mock_post_123/publish`, { method: 'POST' });
            const data = await res.json();
            setPublishResult(data.published_links);
          } catch(e) {
            console.error(e);
            alert("Failed to publish post.");
          }
          setIsPublishing(false);
        }} className="btn-primary flex items-center gap-2 bg-gradient-to-r from-brand-primary to-teal-400 hover:to-teal-300">
          {isPublishing ? <Loader2 className="w-5 h-5 animate-spin"/> : <Send className="w-5 h-5"/>}
          {isPublishing ? "Publishing..." : "Publish Posts"}
        </button>
      </div>

      {publishResult && (
        <div className="fixed inset-0 bg-black/80 flex items-center justify-center z-50">
          <div className="bg-[#1c1c24] p-8 rounded-xl border border-white/10 max-w-md w-full">
            <h2 className="text-2xl font-bold text-white mb-4 flex items-center gap-2"><CheckCircle className="text-green-400 w-6 h-6"/> Published Successfully!</h2>
            <div className="space-y-4 mb-6 max-h-64 overflow-y-auto pr-2">
              {Object.entries(publishResult).map(([plat, link]) => (
                <div key={plat} className="bg-white/5 p-3 rounded-lg border border-white/5">
                  <div className="flex items-center justify-between mb-1">
                    <p className="text-sm font-semibold text-white capitalize flex items-center gap-1.5">
                      {plat}
                    </p>
                    {link.includes('mock_success') ? (
                      <span className="text-[11px] bg-amber-500/10 text-amber-400 border border-amber-500/30 px-2 py-0.5 rounded-full font-medium">Ready / Simulated</span>
                    ) : (
                      <span className="text-[11px] bg-green-500/10 text-green-400 border border-green-500/30 px-2 py-0.5 rounded-full font-medium">Live Published</span>
                    )}
                  </div>
                  {link.includes('mock_success') ? (
                    <div className="text-xs text-gray-300 bg-black/40 p-2.5 rounded border border-white/10 mt-1">
                      <p className="text-amber-300 font-medium mb-1">ℹ️ No Live API Token Connected</p>
                      <p className="text-gray-400 leading-relaxed">Your post copy and graphics are generated and stored locally. You can copy the generated text and image directly to share manually on {plat}.</p>
                    </div>
                  ) : (
                    <a href={link} target="_blank" rel="noreferrer" className="text-brand-primary text-xs hover:underline break-all block mt-1">
                      🔗 View Live Post: {link}
                    </a>
                  )}
                </div>
              ))}
            </div>
            <button onClick={() => { setPublishResult(null); navigate("/"); }} className="btn-primary w-full flex justify-center items-center gap-2">
              <LayoutDashboard className="w-4 h-4"/> Back to Dashboard
            </button>
          </div>
        </div>
      )}
    </motion.div>
  )
}

const APIDocumentationModal = ({ isOpen, onClose }) => {
  const [activeTab, setActiveTab] = useState('meta');

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black/80 backdrop-blur-md flex items-center justify-center z-50 p-4">
      <motion.div initial={{opacity:0, scale:0.95}} animate={{opacity:1, scale:1}} className="bg-[#181824] border border-white/10 rounded-2xl max-w-3xl w-full max-h-[85vh] flex flex-col overflow-hidden shadow-2xl">
        <div className="flex justify-between items-center px-6 py-4 border-b border-white/10 bg-white/5">
          <div className="flex items-center gap-3">
            <HelpCircle className="w-6 h-6 text-brand-primary"/>
            <h2 className="text-xl font-bold text-white">API Keys & Tokens Setup Guide</h2>
          </div>
          <button onClick={onClose} className="p-1 hover:bg-white/10 rounded-lg text-gray-400 hover:text-white transition">
            <X className="w-6 h-6"/>
          </button>
        </div>

        <div className="flex border-b border-white/10 bg-black/30 overflow-x-auto">
          <button onClick={() => setActiveTab('meta')} className={`px-5 py-3 font-medium text-sm border-b-2 transition flex items-center gap-2 whitespace-nowrap ${activeTab === 'meta' ? 'border-brand-primary text-brand-primary bg-white/5' : 'border-transparent text-gray-400 hover:text-white'}`}>
            <Users className="w-4 h-4"/> Meta / Facebook
          </button>
          <button onClick={() => setActiveTab('twitter')} className={`px-5 py-3 font-medium text-sm border-b-2 transition flex items-center gap-2 whitespace-nowrap ${activeTab === 'twitter' ? 'border-brand-primary text-brand-primary bg-white/5' : 'border-transparent text-gray-400 hover:text-white'}`}>
            <Hash className="w-4 h-4"/> Twitter / X
          </button>
          <button onClick={() => setActiveTab('linkedin')} className={`px-5 py-3 font-medium text-sm border-b-2 transition flex items-center gap-2 whitespace-nowrap ${activeTab === 'linkedin' ? 'border-brand-primary text-brand-primary bg-white/5' : 'border-transparent text-gray-400 hover:text-white'}`}>
            <Briefcase className="w-4 h-4"/> LinkedIn
          </button>
          <button onClick={() => setActiveTab('ai')} className={`px-5 py-3 font-medium text-sm border-b-2 transition flex items-center gap-2 whitespace-nowrap ${activeTab === 'ai' ? 'border-brand-primary text-brand-primary bg-white/5' : 'border-transparent text-gray-400 hover:text-white'}`}>
            <Sparkles className="w-4 h-4"/> AI LLM (Mistral/OpenAI)
          </button>
        </div>

        <div className="p-6 overflow-y-auto flex-1 space-y-6 text-gray-300 text-sm leading-relaxed">
          {activeTab === 'meta' && (
            <div className="space-y-4">
              <h3 className="text-lg font-bold text-white flex items-center gap-2">📘 How to get Facebook Page Access Token</h3>
              <ol className="list-decimal pl-5 space-y-2">
                <li>Go to the <a href="https://developers.facebook.com/tools/explorer/" target="_blank" rel="noreferrer" className="text-brand-primary hover:underline font-medium">Meta Graph API Explorer</a>.</li>
                <li>In the right panel, under <strong>Meta App</strong>, select your Facebook App.</li>
                <li>Under <strong>User or Page</strong>, click the dropdown and select <strong>"Get Page Access Token"</strong>.</li>
                <li>Select your Facebook Page (e.g., <em>Devsilpage</em>) and approve the login prompt.</li>
                <li>
                  Under <strong>Permissions</strong> (bottom right), click <em>Add a Permission</em> and make sure you add:
                  <ul className="list-disc pl-5 mt-1 space-y-1 text-xs text-yellow-400 font-mono">
                    <li>pages_manage_posts (REQUIRED for posting)</li>
                    <li>pages_read_engagement</li>
                    <li>pages_show_list</li>
                  </ul>
                </li>
                <li>Click the blue <strong>"Generate Access Token"</strong> button.</li>
                <li>Copy the token generated at the top and paste it into the <code>META_PAGE_ACCESS_TOKEN</code> input field.</li>
              </ol>
              <div className="p-3 bg-blue-500/10 border border-blue-500/20 rounded-lg text-xs text-blue-300">
                💡 <strong>Pro Tip (Never-Expiring Token):</strong> Paste your short token into the <a href="https://developers.facebook.com/tools/debug/accesstoken/" target="_blank" rel="noreferrer" className="underline">Access Token Debugger</a>, click <em>Extend Access Token</em> to get a 60-day token, then query <code>GET /v18.0/me/accounts</code> in Graph Explorer to get a Page token that <strong>never expires</strong>!
              </div>
            </div>
          )}

          {activeTab === 'twitter' && (
            <div className="space-y-4">
              <h3 className="text-lg font-bold text-white flex items-center gap-2">🐦 How to get Twitter / X API Keys</h3>
              <ol className="list-decimal pl-5 space-y-2">
                <li>Go to the <a href="https://developer.twitter.com/en/portal/dashboard" target="_blank" rel="noreferrer" className="text-brand-primary hover:underline font-medium">Twitter Developer Portal</a>.</li>
                <li>Create a Project & App under the Free or Basic tier.</li>
                <li>Under App Settings $\rightarrow$ <strong>User Authentication Settings</strong>, enable OAuth 1.0a / OAuth 2.0 with <strong>"Read and Write"</strong> permissions.</li>
                <li>Navigate to the <strong>Keys and Tokens</strong> tab.</li>
                <li>Generate and copy:
                  <ul className="list-disc pl-5 mt-1 space-y-1 font-mono text-xs text-brand-primary">
                    <li>API Key & API Key Secret</li>
                    <li>Access Token & Access Token Secret</li>
                  </ul>
                </li>
              </ol>
            </div>
          )}

          {activeTab === 'linkedin' && (
            <div className="space-y-4">
              <h3 className="text-lg font-bold text-white flex items-center gap-2">💼 How to get LinkedIn Access Token</h3>
              <ol className="list-decimal pl-5 space-y-2">
                <li>Go to the <a href="https://developer.linkedin.com/" target="_blank" rel="noreferrer" className="text-brand-primary hover:underline font-medium">LinkedIn Developer Portal</a> and create an App.</li>
                <li>Under the <strong>Products</strong> tab, request access to <strong>"Share on LinkedIn"</strong>.</li>
                <li>Under the <strong>Auth</strong> tab, use the <strong>OAuth 2.0 Tools</strong> to generate a user token with <code>w_member_social</code> (write) scope.</li>
                <li>Copy the 60-day token into the <code>LINKEDIN_ACCESS_TOKEN</code> field.</li>
              </ol>
            </div>
          )}

          {activeTab === 'ai' && (
            <div className="space-y-4">
              <h3 className="text-lg font-bold text-white flex items-center gap-2">🤖 How to get LLM API Keys</h3>
              <ol className="list-decimal pl-5 space-y-2">
                <li>For <strong>Mistral AI</strong>: Go to <a href="https://console.mistral.ai/" target="_blank" rel="noreferrer" className="text-brand-primary hover:underline font-medium">console.mistral.ai</a> $\rightarrow$ API Keys $\rightarrow$ Create new key.</li>
                <li>For <strong>OpenAI</strong>: Go to <a href="https://platform.openai.com/api-keys" target="_blank" rel="noreferrer" className="text-brand-primary hover:underline font-medium">platform.openai.com/api-keys</a> $\rightarrow$ Create secret key.</li>
              </ol>
            </div>
          )}
        </div>

        <div className="p-4 border-t border-white/10 bg-black/40 flex justify-end">
          <button onClick={onClose} className="btn-primary py-2 px-6 text-sm">Close Guide</button>
        </div>
      </motion.div>
    </div>
  );
};

const SettingsPage = () => {
  const [activeSection, setActiveSection] = useState('brand');
  const [brandKit, setBrandKit] = useState(null);
  const [apiKeys, setApiKeys] = useState({
    mistral_api_key: "",
    twitter_api_key: "",
    twitter_api_secret: "",
    twitter_access_token: "",
    twitter_access_token_secret: "",
    linkedin_access_token: "",
    meta_app_id: "",
    meta_page_access_token: "",
    slack_webhook_url: ""
  });
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [showDocsModal, setShowDocsModal] = useState(false);

  useEffect(() => {
    Promise.all([
      fetch(`${API_BASE_URL}/api/settings/brand`).then(res => res.json()),
      fetch(`${API_BASE_URL}/api/settings/keys`).then(res => res.json())
    ]).then(([brandData, keysData]) => {
      setBrandKit(brandData);
      if (keysData) setApiKeys(keysData);
      setLoading(false);
    }).catch(err => {
      console.error(err);
      setLoading(false);
    });
  }, []);

  const handleSaveBrand = async () => {
    setSaving(true);
    try {
      await fetch(`${API_BASE_URL}/api/settings/brand`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(brandKit)
      });
      alert('Brand configuration saved successfully!');
    } catch (err) {
      console.error(err);
      alert('Failed to save brand settings.');
    }
    setSaving(false);
  };

  const handleSaveKeys = async () => {
    setSaving(true);
    try {
      await fetch(`${API_BASE_URL}/api/settings/keys`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(apiKeys)
      });
      alert('API keys saved to .env file and memory successfully!');
    } catch (err) {
      console.error(err);
      alert('Failed to save API keys.');
    }
    setSaving(false);
  };

  if (loading) return <div className="text-center mt-20 text-brand-primary"><Loader2 className="w-10 h-10 animate-spin mx-auto"/></div>;

  return (
    <motion.div initial={{opacity:0, y:20}} animate={{opacity:1, y:0}} className="glass-panel p-8 max-w-4xl mx-auto mt-8 relative">
      <APIDocumentationModal isOpen={showDocsModal} onClose={() => setShowDocsModal(false)} />

      {/* Help Docs Banner */}
      <div className="bg-gradient-to-r from-blue-600/20 via-teal-500/20 to-purple-600/20 border border-brand-primary/40 rounded-xl p-5 mb-8 flex items-center justify-between shadow-lg">
        <div className="flex items-center gap-4">
          <div className="p-3 bg-brand-primary/20 rounded-lg text-brand-primary">
            <HelpCircle className="w-6 h-6"/>
          </div>
          <div>
            <h3 className="font-bold text-white text-base">Need help accessing API keys or Facebook/Twitter/LinkedIn Tokens?</h3>
            <p className="text-xs text-gray-300">Read our interactive step-by-step documentation guide to generate and renew access tokens.</p>
          </div>
        </div>
        <button onClick={() => setShowDocsModal(true)} className="btn-accent text-sm py-2 px-4 whitespace-nowrap flex items-center gap-2">
          <BookOpen className="w-4 h-4"/> Open Help Docs
        </button>
      </div>

      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold flex items-center gap-3 text-white"><Settings className="w-8 h-8 text-brand-primary"/> Application Settings</h1>
        <div className="flex bg-white/5 p-1 rounded-lg border border-white/10">
          <button onClick={() => setActiveSection('brand')} className={`px-4 py-2 text-sm font-medium rounded-md transition ${activeSection === 'brand' ? 'bg-brand-primary text-white shadow' : 'text-gray-400 hover:text-white'}`}>
            Brand Styling
          </button>
          <button onClick={() => setActiveSection('keys')} className={`px-4 py-2 text-sm font-medium rounded-md transition ${activeSection === 'keys' ? 'bg-brand-primary text-white shadow' : 'text-gray-400 hover:text-white'}`}>
            API Keys & .env Integrations
          </button>
        </div>
      </div>

      {activeSection === 'brand' && brandKit && (
        <div className="space-y-6">
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">Company / Brand Name</label>
            <input 
              type="text" 
              value={brandKit.brand_name} 
              onChange={e => setBrandKit({...brandKit, brand_name: e.target.value})}
              className="w-full bg-white/5 border border-white/10 rounded-lg p-3 text-white focus:outline-none focus:border-brand-primary" 
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2 flex items-center justify-between">
              Brand Logo
              {brandKit.logo_path && <span className="text-brand-accent text-xs">Current: {brandKit.logo_path}</span>}
            </label>
            <input 
              type="file" 
              accept="image/*"
              onChange={async (e) => {
                if (e.target.files && e.target.files[0]) {
                  const formData = new FormData();
                  formData.append("file", e.target.files[0]);
                  const res = await fetch(`${API_BASE_URL}/api/settings/brand/logo`, {
                    method: 'POST',
                    body: formData
                  });
                  const data = await res.json();
                  if (data.status === 'success') {
                    setBrandKit({...brandKit, logo_path: data.logo_path});
                    alert('Logo uploaded successfully!');
                  }
                }
              }}
              className="w-full bg-white/5 border border-white/10 rounded-lg p-2 text-white file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-brand-primary file:text-white hover:file:bg-brand-secondary" 
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">Brand Voice / Tone</label>
            <textarea 
              value={brandKit.tone_of_voice} 
              onChange={e => setBrandKit({...brandKit, tone_of_voice: e.target.value})}
              className="w-full bg-white/5 border border-white/10 rounded-lg p-3 text-white focus:outline-none focus:border-brand-primary h-24" 
              placeholder="e.g. Professional but witty..."
            />
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {Object.entries(brandKit.colors || {}).map(([key, value]) => (
              <div key={key}>
                <label className="block text-sm font-medium text-gray-300 mb-2 capitalize">{key} Color</label>
                <div className="flex gap-2 items-center">
                  <input type="color" value={value} onChange={e => setBrandKit({...brandKit, colors: {...brandKit.colors, [key]: e.target.value}})} className="w-10 h-10 rounded cursor-pointer bg-transparent border-0"/>
                  <input type="text" value={value} onChange={e => setBrandKit({...brandKit, colors: {...brandKit.colors, [key]: e.target.value}})} className="w-full bg-white/5 border border-white/10 rounded-lg p-2 text-sm text-white" />
                </div>
              </div>
            ))}
          </div>

          <div className="mt-8 flex justify-end">
            <button onClick={handleSaveBrand} disabled={saving} className="btn-primary flex items-center gap-2">
              {saving ? <Loader2 className="w-5 h-5 animate-spin"/> : <Save className="w-5 h-5"/>} 
              Save Brand Configuration
            </button>
          </div>
        </div>
      )}

      {activeSection === 'keys' && (
        <div className="space-y-6">
          <div className="bg-white/5 p-4 rounded-xl border border-white/10 space-y-4">
            <h3 className="text-lg font-bold text-brand-primary flex items-center gap-2"><Sparkles className="w-5 h-5"/> AI Model Credentials</h3>
            <div>
              <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">Mistral / OpenAI API Key</label>
              <input type="password" value={apiKeys.mistral_api_key} onChange={e => setApiKeys({...apiKeys, mistral_api_key: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-3 text-sm text-white font-mono" placeholder="sk-..." />
            </div>
          </div>

          <div className="bg-white/5 p-4 rounded-xl border border-white/10 space-y-4">
            <h3 className="text-lg font-bold text-blue-400 flex items-center gap-2"><Users className="w-5 h-5"/> Meta / Facebook Settings</h3>
            <div>
              <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">Meta Page Access Token (META_PAGE_ACCESS_TOKEN)</label>
              <input type="password" value={apiKeys.meta_page_access_token} onChange={e => setApiKeys({...apiKeys, meta_page_access_token: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-3 text-sm text-white font-mono" placeholder="EAATqi..." />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">Meta App / Page ID (META_APP_ID)</label>
              <input type="text" value={apiKeys.meta_app_id} onChange={e => setApiKeys({...apiKeys, meta_app_id: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-3 text-sm text-white font-mono" placeholder="Leave empty for 'me' fallback or paste Page ID" />
            </div>
          </div>

          <div className="bg-white/5 p-4 rounded-xl border border-white/10 space-y-4">
            <h3 className="text-lg font-bold text-cyan-400 flex items-center gap-2"><Hash className="w-5 h-5"/> Twitter / X Settings</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">API Key</label>
                <input type="password" value={apiKeys.twitter_api_key} onChange={e => setApiKeys({...apiKeys, twitter_api_key: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-2.5 text-xs text-white font-mono" />
              </div>
              <div>
                <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">API Secret</label>
                <input type="password" value={apiKeys.twitter_api_secret} onChange={e => setApiKeys({...apiKeys, twitter_api_secret: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-2.5 text-xs text-white font-mono" />
              </div>
              <div>
                <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">Access Token</label>
                <input type="password" value={apiKeys.twitter_access_token} onChange={e => setApiKeys({...apiKeys, twitter_access_token: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-2.5 text-xs text-white font-mono" />
              </div>
              <div>
                <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">Access Token Secret</label>
                <input type="password" value={apiKeys.twitter_access_token_secret} onChange={e => setApiKeys({...apiKeys, twitter_access_token_secret: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-2.5 text-xs text-white font-mono" />
              </div>
            </div>
          </div>

          <div className="bg-white/5 p-4 rounded-xl border border-white/10 space-y-4">
            <h3 className="text-lg font-bold text-sky-400 flex items-center gap-2"><Briefcase className="w-5 h-5"/> LinkedIn Settings</h3>
            <div>
              <label className="block text-xs font-semibold uppercase text-gray-400 mb-1">LinkedIn Access Token (LINKEDIN_ACCESS_TOKEN)</label>
              <input type="password" value={apiKeys.linkedin_access_token} onChange={e => setApiKeys({...apiKeys, linkedin_access_token: e.target.value})} className="w-full bg-black/40 border border-white/10 rounded-lg p-3 text-sm text-white font-mono" />
            </div>
          </div>

          <div className="mt-8 flex justify-end">
            <button onClick={handleSaveKeys} disabled={saving} className="btn-primary flex items-center gap-2">
              {saving ? <Loader2 className="w-5 h-5 animate-spin"/> : <Save className="w-5 h-5"/>} 
              Save Keys to .env File
            </button>
          </div>
        </div>
      )}
    </motion.div>
  )
}

const Navigation = () => {
  const [showNavDocsModal, setShowNavDocsModal] = useState(false);

  return (
    <nav className="glass-panel mx-auto mt-6 max-w-6xl flex items-center justify-between px-8 py-4">
      <APIDocumentationModal isOpen={showNavDocsModal} onClose={() => setShowNavDocsModal(false)} />
      <Link to="/" className="flex items-center gap-3 group">
        <div className="w-10 h-10 bg-gradient-to-br from-brand-primary to-teal-600 rounded-lg flex items-center justify-center font-bold text-xl shadow-lg group-hover:shadow-brand-primary/50 transition">AI</div>
        <span className="font-bold text-xl tracking-wide text-transparent bg-clip-text bg-gradient-to-r from-white to-gray-400">Social Agent</span>
      </Link>
      <div className="flex gap-6 items-center">
        <Link to="/" className="text-gray-300 hover:text-white flex items-center gap-2 transition"><LayoutDashboard className="w-4 h-4"/> Dashboard</Link>
        <Link to="/settings" className="text-gray-300 hover:text-white flex items-center gap-2 transition"><Settings className="w-4 h-4"/> Settings</Link>
        <button onClick={() => setShowNavDocsModal(true)} className="text-brand-accent hover:text-teal-300 flex items-center gap-1.5 transition text-sm font-medium bg-brand-accent/10 px-3 py-1.5 rounded-lg border border-brand-accent/30">
          <BookOpen className="w-4 h-4"/> API Guide
        </button>
      </div>
    </nav>
  );
};

function App() {
  return (
    <Router>
      <div className="min-h-screen flex flex-col overflow-x-hidden">
        <Navigation />
        <main className="flex-1 p-6 relative">
          <AnimatePresence mode="wait">
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/generate" element={<GeneratePost />} />
              <Route path="/upload" element={<UploadPost />} />
              <Route path="/review-text" element={<ReviewText />} />
              <Route path="/review-design" element={<ReviewDesign />} />
              <Route path="/settings" element={<SettingsPage />} />
            </Routes>
          </AnimatePresence>
        </main>
      </div>
    </Router>
  )
}

export default App


