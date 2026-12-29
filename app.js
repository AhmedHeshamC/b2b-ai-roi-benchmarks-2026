(function(){
  const RAW_CSV = "dataset_id,metric_id,label,unit,baseline_low,baseline_high,ai_low,ai_high,calculator_url\nfnol_us_pc_2026,fnol_handle_time_minutes,Average FNOL Intake Handle Time,minutes,10.5,14.5,4.8,6.8,https://fnolagent.com/\nfnol_us_pc_2026,fnol_cost_per_call_usd,Fully Loaded Cost Per Contained FNOL Call,USD,11.0,24.0,1.4,3.5,https://fnolagent.com/\nfnol_us_pc_2026,routine_containment_pct,Routine FNOL Containment Rate,percent,0.0,15.0,65.0,82.0,https://fnolagent.com/\nsoc2_us_startup_2026,cpa_audit_fee_usd,AICPA CPA Audit Fee (Type I + II / Type II),USD,18000.0,45000.0,12000.0,32000.0,https://soc2agent.net/\nsoc2_us_startup_2026,internal_engineering_hours,Internal Engineering & Ops Readiness Hours,hours,220.0,380.0,45.0,95.0,https://soc2agent.net/\nsoc2_us_startup_2026,time_to_type1_weeks,Time to SOC 2 Type I Audit-Ready,weeks,16.0,28.0,4.0,8.0,https://soc2agent.net/\ncontract_redline_clm_2026,cost_per_msa_usd,Unit Review Cost Per Commercial MSA / DPA,USD,2200.0,4800.0,180.0,340.0,https://redlineagent.net/\ncontract_redline_clm_2026,first_pass_turnaround_hours,First-Pass Contract Issue-Spotting Turnaround,hours,24.0,96.0,0.25,0.75,https://redlineagent.net/\ncontract_redline_clm_2026,outside_counsel_spend_reduction_pct,Routine Outside-Counsel Spend Reduction,percent,0.0,10.0,25.0,38.0,https://redlineagent.net/\nprocurement_rfq_ai_2026,buyer_hours_per_rfq,Manual Buyer / Estimator Hours Per RFQ,hours,2.5,5.5,0.4,1.1,https://rfqagent.net/\nprocurement_rfq_ai_2026,competitive_bids_per_rfq,Competitive Supplier Bids Collected Per RFQ,bids,1.1,1.8,3.0,4.5,https://rfqagent.net/\nprocurement_rfq_ai_2026,direct_material_price_savings_pct,Unit-Price Variance Savings on Addressable Spend,percent,0.0,1.0,2.0,5.0,https://rfqagent.net/\nkya_agentic_payments_2026,agent_dispute_loss_bps,Autonomous Agent Unauthorized Spend & Dispute Loss Rate,bps,28.0,55.0,5.0,12.0,https://kyascreening.com/\nkya_agentic_payments_2026,manual_agent_review_cost_usd,Compliance Analyst Triage Cost Per Escalated Agent Flag,USD,14.0,26.0,1.8,4.5,https://kyascreening.com/\nkya_agentic_payments_2026,annual_kya_stack_tco_usd,Year-1 KYA Screening Infrastructure Total Cost of Ownership,USD,245000.0,370000.0,28000.0,75000.0,https://kyascreening.com/\n";
  const pills = Array.from(document.querySelectorAll(".filter-pill"));
  const cards = Array.from(document.querySelectorAll(".suite-card"));
  const searchEl = document.getElementById("hub-filter");
  const emptyEl = document.getElementById("empty-msg");
  let activeGroup = "all";

  function copyTextSafe(text, msgEl, okMsg, failMsg) {
    function fallbackCopy() {
      try {
        const ta = document.createElement("textarea");
        ta.value = String(text || "");
        ta.setAttribute("readonly", "");
        ta.style.position = "fixed";
        ta.style.top = "-9999px";
        ta.style.left = "-9999px";
        document.body.appendChild(ta);
        ta.focus();
        ta.select();
        const ok = Boolean(document.execCommand && document.execCommand("copy"));
        document.body.removeChild(ta);
        if (msgEl) msgEl.textContent = ok ? okMsg : failMsg;
      } catch (_err) {
        if (msgEl) msgEl.textContent = failMsg;
      }
    }
    if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
      navigator.clipboard.writeText(String(text || "")).then(function(){
        if (msgEl) msgEl.textContent = okMsg;
      }).catch(fallbackCopy);
    } else {
      fallbackCopy();
    }
  }

  function applyFilter(){
    const q = String((searchEl && searchEl.value) || "").trim().toLowerCase().slice(0, 80);
    let shown = 0;
    cards.forEach(function(card){
      const grp = card.getAttribute("data-group") || "";
      const hay = card.getAttribute("data-search") || "";
      const groupOk = (activeGroup === "all") || (grp === activeGroup);
      const queryOk = !q || hay.indexOf(q) !== -1;
      const vis = groupOk && queryOk;
      card.hidden = !vis;
      if (vis) shown++;
    });
    if (emptyEl) emptyEl.hidden = shown > 0;
  }

  pills.forEach(function(btn){
    btn.addEventListener("click", function(){
      pills.forEach(function(p){
        p.classList.remove("active");
        p.setAttribute("aria-selected", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-selected", "true");
      activeGroup = btn.getAttribute("data-filter") || "all";
      applyFilter();
    });
  });

  if (searchEl) searchEl.addEventListener("input", applyFilter);

  const copyBtn = document.getElementById("copy-csv-btn");
  const copyMsg = document.getElementById("csv-copy-msg");
  if (copyBtn && copyMsg) {
    copyBtn.addEventListener("click", function(){
      copyTextSafe(
        RAW_CSV,
        copyMsg,
        "Master summary_2026.csv copied to clipboard.",
        "Clipboard copy blocked by browser permissions — click 'Open CSV File' instead."
      );
    });
  }
})();
