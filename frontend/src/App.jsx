
import { useState } from "react";
import "./App.css";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {
  const [question, setQuestion] = useState("");
  const [maxSources, setMaxSources] = useState(5);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const [page, setPage] = useState("research");
  const [history, setHistory] = useState([]);
  const [reports, setReports] = useState([]);
  const [selectedRecord, setSelectedRecord] = useState(null);
  const [listLoading, setListLoading] = useState(false);
  const [message, setMessage] = useState("");

  // Start new research
  async function handleResearch() {
    if (question.trim().length < 5) {
      setError("Enter a research question with at least 5 characters.");
      return;
    }

    setLoading(true);
    setError("");
    setMessage("");
    setResult(null);
    setSelectedRecord(null);

    try {
      const response = await fetch(`${API}/research`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question,
          max_sources: maxSources,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Research request failed.");
      }

      setResult(data);
      setMessage("Research completed and saved to history.");

    } catch (err) {
      setError(err.message || "Unable to connect to backend.");
    } finally {
      setLoading(false);
    }
  }

  // Load research history
  async function loadHistory() {
    setPage("history");
    setListLoading(true);
    setError("");
    setMessage("");
    setSelectedRecord(null);

    try {
      const response = await fetch(`${API}/history`);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not load history.");
      }

      setHistory(data.history || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setListLoading(false);
    }
  }

  // Load saved reports
  async function loadReports() {
    setPage("reports");
    setListLoading(true);
    setError("");
    setMessage("");
    setSelectedRecord(null);

    try {
      const response = await fetch(`${API}/reports`);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not load reports.");
      }

      setReports(data.reports || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setListLoading(false);
    }
  }

  // Open previous research
  async function openHistory(id) {
    setListLoading(true);
    setError("");

    try {
      const response = await fetch(`${API}/history/${id}`);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not open research.");
      }

      setSelectedRecord(data);
      setResult(data.result);
    } catch (err) {
      setError(err.message);
    } finally {
      setListLoading(false);
    }
  }

  // Open saved report
  async function openReport(id) {
    setListLoading(true);
    setError("");

    try {
      const response = await fetch(`${API}/reports/${id}`);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not open report.");
      }

      setSelectedRecord(data);
      setResult(data.result);
    } catch (err) {
      setError(err.message);
    } finally {
      setListLoading(false);
    }
  }

  // Save a report
  async function handleSaveReport() {
    const researchId =
      result?.research_id || selectedRecord?.id;

    if (!researchId) {
      setError("Research ID is missing. Run new research first.");
      return;
    }

    try {
      setError("");
      setMessage("");

      const response = await fetch(
        `${API}/reports/save/${researchId}`,
        { method: "POST" }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not save report.");
      }

      setMessage("Report saved successfully!");

      if (page === "reports") {
        await loadReports();
      }
    } catch (err) {
      setError(err.message);
    }
  }

  // Delete research history
  async function deleteHistory(id) {
    if (!window.confirm("Delete this research history record?")) {
      return;
    }

    try {
      const response = await fetch(`${API}/history/${id}`, {
        method: "DELETE",
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not delete history.");
      }

      setHistory((previous) =>
        previous.filter((item) => item.id !== id)
      );

      setMessage("Research history deleted.");
      setSelectedRecord(null);
      setResult(null);
    } catch (err) {
      setError(err.message);
    }
  }

  // Delete saved report
  async function deleteReport(id) {
    if (!window.confirm("Delete this saved report?")) {
      return;
    }

    try {
      const response = await fetch(`${API}/reports/${id}`, {
        method: "DELETE",
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not delete report.");
      }

      setReports((previous) =>
        previous.filter((item) => item.id !== id)
      );

      setMessage("Saved report deleted.");
      setSelectedRecord(null);
      setResult(null);
    } catch (err) {
      setError(err.message);
    }
  }

  function showResearchPage() {
    setPage("research");
    setResult(null);
    setSelectedRecord(null);
    setError("");
    setMessage("");
  }

  // Shared research results display
  
  function renderResults(data) {
    if (!data) return null;

    const sources = data.sources || [];
    const claims = data.claim_evidence?.claims || [];
    const missing = data.missing_information || {};
    const conflicts = data.contradictions?.possible_conflicts || [];
    const report = data.research_report || {};

    return (
      <section className="results modern-results">

        <div className="results-heading">
          <div>
            <span className="eyebrow">RESEARCH ANALYSIS</span>
            <h2>Research Results</h2>
            <p className="research-question">{data.question}</p>
          </div>

          <button className="save-report-button" onClick={handleSaveReport}>
            ▣ Save Report
          </button>
        </div>

        {/* STATISTICS */}
        <div className="modern-stats">
          <div className="stat-card">
            <span className="stat-icon">◉</span>
            <strong>{data.total_sources ?? 0}</strong>
            <span>Sources collected</span>
          </div>

          <div className="stat-card">
            <span className="stat-icon">✓</span>
            <strong>{data.successfully_extracted ?? 0}</strong>
            <span>Successfully extracted</span>
          </div>

          <div className="stat-card">
            <span className="stat-icon">▤</span>
            <strong>{data.claim_evidence?.total_claims ?? 0}</strong>
            <span>Candidate findings</span>
          </div>

          <div className="stat-card">
            <span className="stat-icon">⌕</span>
            <strong>{data.citation_verification?.verified_citations ?? 0}</strong>
            <span>Text checks passed</span>
          </div>
        </div>

        {/* EXECUTIVE SUMMARY */}
        <div className="analysis-panel summary-panel">
          <div className="panel-heading">
            <span>01</span>
            <h3>Executive Summary</h3>
          </div>

          <p>
            {report.executive_summary ||
              "No executive summary available."}
          </p>
        </div>

        {/* SOURCES */}
        <div className="analysis-panel">
          <div className="panel-heading">
            <span>02</span>
            <h3>Collected Sources</h3>
            <small>{sources.length} sources</small>
          </div>

          <div className="modern-source-grid">
            {sources.map((source, index) => (
              <article className="modern-source-card" key={source.url || index}>
                <div className="source-card-top">
                  <span className="source-number">
                    SOURCE {String(index + 1).padStart(2, "0")}
                  </span>

                  <span className={
                    source.extraction_status === "success"
                      ? "extraction-badge success-badge"
                      : "extraction-badge warning-badge"
                  }>
                    {source.extraction_status}
                  </span>
                </div>

                <h4>{source.title || "Untitled source"}</h4>

                <p className="source-snippet">
                  {source.snippet || "No description available."}
                </p>

                <div className="source-card-bottom">
                  <span>Quality score: {source.quality_score ?? 0}/100</span>
                  <a href={source.url} target="_blank" rel="noreferrer">
                    Visit source ↗
                  </a>
                </div>
              </article>
            ))}
          </div>

          {sources.length === 0 && (
            <p>No sources were collected.</p>
          )}
        </div>

        {/* CANDIDATE FINDINGS */}
        <div className="analysis-panel">
          <div className="panel-heading">
            <span>03</span>
            <h3>Candidate Findings</h3>
            <small>{claims.length} findings</small>
          </div>

          <div className="findings-list">
            {claims.map((claim, index) => (
              <article className="finding-card" key={index}>
                <div className="finding-number">
                  {String(index + 1).padStart(2, "0")}
                </div>

                <div className="finding-content">
                  <p>{claim.claim}</p>
                  <a
                    href={claim.source_url}
                    target="_blank"
                    rel="noreferrer"
                  >
                    {claim.source_title || "View source"} ↗
                  </a>
                </div>
              </article>
            ))}
          </div>

          {claims.length === 0 && (
            <p>No candidate findings available.</p>
          )}
        </div>

        {/* COVERAGE */}
        <div className="analysis-panel">
          <div className="panel-heading">
            <span>04</span>
            <h3>Research Coverage</h3>
          </div>

          <div className="coverage-row">
            <div>
              <strong>{missing.coverage_percentage ?? 0}%</strong>
              <span>Keyword coverage</span>
            </div>

            <div className="coverage-track">
              <div
                className="coverage-fill"
                style={{
                  width: `${Math.min(
                    100,
                    Math.max(0, missing.coverage_percentage ?? 0)
                  )}%`
                }}
              />
            </div>
          </div>

          <p className="coverage-note">
            {missing.coverage_note ||
              "Coverage is based on keyword matching, not guaranteed research completeness."}
          </p>

          <h4>Missing keywords</h4>
          <div className="keyword-list">
            {missing.missing_keywords?.length ? (
              missing.missing_keywords.map((word, index) => (
                <span className="keyword-tag" key={index}>{word}</span>
              ))
            ) : (
              <span>No missing keywords detected.</span>
            )}
          </div>

          <h4>Missing dimensions</h4>
          <div className="keyword-list">
            {missing.missing_dimensions?.length ? (
              missing.missing_dimensions.map((item, index) => (
                <span className="keyword-tag" key={index}>{item}</span>
              ))
            ) : (
              <span>No missing dimensions detected.</span>
            )}
          </div>
        </div>

        {/* POSSIBLE CONFLICTS */}
        <div className="analysis-panel">
          <div className="panel-heading">
            <span>05</span>
            <h3>Potential Contradictions</h3>
            <small>{conflicts.length} possible conflicts</small>
          </div>

          {conflicts.length > 0 ? (
            conflicts.map((conflict, index) => (
              <article className="conflict-card" key={index}>
                <h4>Possible conflict {index + 1}</h4>

                <p>{conflict.source_a?.statement}</p>
                <a href={conflict.source_a?.url} target="_blank" rel="noreferrer">
                  {conflict.source_a?.title || "First source"} ↗
                </a>

                <p>{conflict.source_b?.statement}</p>
                <a href={conflict.source_b?.url} target="_blank" rel="noreferrer">
                  {conflict.source_b?.title || "Second source"} ↗
                </a>
              </article>
            ))
          ) : (
            <p>No possible conflicts detected by the current rule-based checker.</p>
          )}

          <p className="coverage-note">
            Possible conflicts are automatically detected and are not
            independently verified contradictions.
          </p>
        </div>

        {/* SAVE */}
        <div className="final-report-panel">
          <div>
            <h3>Research report ready</h3>
            <p>Your collected research is available to save for later.</p>
          </div>

          <button className="save-report-button" onClick={handleSaveReport}>
            Save Research Report →
          </button>
        </div>

      </section>
    );
  }


  return (
    <div className="app">
      <aside className="sidebar">
        <h2>DeepTrace<span>.</span></h2>

        <p className="side-label">WORKSPACE</p>

        <div
          className={`nav-item ${page === "research" ? "active" : ""}`}
          onClick={showResearchPage}
        >
          ⌕ New Research
        </div>

        <div
          className={`nav-item ${page === "history" ? "active" : ""}`}
          onClick={loadHistory}
        >
          ◷ Research History
        </div>

        <div
          className={`nav-item ${page === "reports" ? "active" : ""}`}
          onClick={loadReports}
        >
          ▤ Saved Reports
        </div>

        <div className="sidebar-bottom">
          <p>DeepTrace Research Platform</p>
          <small>Version 1.0.0</small>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <span>Research Workspace</span>
          <span className="status">● System Online</span>
        </header>

        {error && <p className="error">{error}</p>}
        {message && <p className="success-message">{message}</p>}

        {/* NEW RESEARCH PAGE */}
        {page === "research" && (
          <>
            <section className="hero">
              <div className="eyebrow">AUTONOMOUS WEB RESEARCH</div>
              <h1>
                Turn questions into<br />
                <span>clear research insights.</span>
              </h1>
              <p>
                Search the web, collect evidence, identify missing
                information and generate structured research reports.
              </p>
            </section>

            <section className="research-card">
              <label>YOUR RESEARCH QUESTION</label>

              <textarea
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder="Enter your research question..."
              />

              <div className="card-footer">
                <div>
                  <label htmlFor="sources">MAXIMUM SOURCES</label>
                  <select
                    id="sources"
                    value={maxSources}
                    onChange={(e) =>
                      setMaxSources(Number(e.target.value))
                    }
                  >
                    <option value={5}>5 Sources</option>
                    <option value={10}>10 Sources</option>
                    <option value={15}>15 Sources</option>
                    <option value={20}>20 Sources</option>
                  </select>
                </div>

                <button onClick={handleResearch} disabled={loading}>
                  {loading ? "Researching..." : "Start Research →"}
                </button>
              </div>

              {loading && (
                <p className="loading-message">
                  Searching and analyzing available sources. Please wait...
                </p>
              )}
            </section>

            {renderResults(result)}
          </>
        )}

        {/* RESEARCH HISTORY PAGE */}
        {page === "history" && (
          <section className="results">
            <h2>Research History</h2>
            <p>View your previous research activities.</p>

            {listLoading ? (
              <p>Loading research history...</p>
            ) : history.length === 0 ? (
              <p>No research history found. Start a new research first.</p>
            ) : (
              history.map((item) => (
                <article className="source-item" key={item.id}>
                  <h4>{item.question}</h4>

                  <p>
                    Sources: {item.total_sources} |
                    {" "}Extracted: {item.successfully_extracted}
                  </p>

                  <small>{new Date(item.created_at).toLocaleString()}</small>

                  <div className="record-actions">
                    <button onClick={() => openHistory(item.id)}>
                      Open Research
                    </button>
                    <button
                      className="delete-button"
                      onClick={() => deleteHistory(item.id)}
                    >
                      Delete
                    </button>
                  </div>
                </article>
              ))
            )}

            {selectedRecord && renderResults(result)}
          </section>
        )}

        {/* SAVED REPORTS PAGE */}
        {page === "reports" && (
          <section className="results">
            <h2>Saved Reports</h2>
            <p>Your saved research reports.</p>

            {listLoading ? (
              <p>Loading saved reports...</p>
            ) : reports.length === 0 ? (
              <p>No saved reports yet. Open research and click Save Research Report.</p>
            ) : (
              reports.map((item) => (
                <article className="source-item" key={item.id}>
                  <h4>{item.question}</h4>

                  <small>{new Date(item.created_at).toLocaleString()}</small>

                  <div className="record-actions">
                    <button onClick={() => openReport(item.id)}>
                      Open Report
                    </button>
                    <button
                      className="delete-button"
                      onClick={() => deleteReport(item.id)}
                    >
                      Delete
                    </button>
                  </div>
                </article>
              ))
            )}

            {selectedRecord && renderResults(result)}
          </section>
        )}

        <footer>
          DeepTrace © 2026 · Autonomous Web Research Platform
        </footer>
      </main>
    </div>
  );
}

export default App;
