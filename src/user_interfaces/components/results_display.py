import streamlit as st
from typing import List, Dict, Any
from ...schema.models import QueryResponse

class ResultsDisplay:
    """Component for displaying query results"""
    
    def render(self, response: QueryResponse):
        """Render the query results"""
        
        if not response:
            st.error("No response to display")
            return
        
        self._render_main_answer(response)
    
    def _render_main_answer(self, response: QueryResponse):
        """Render the main answer"""
        
        st.markdown("Answer")
        st.markdown(response.answer)
        
        if response.confidence_score is not None:
            confidence_text = self._get_confidence_text(response.confidence_score)
            st.info(f"Confidence: {confidence_text}")
    
    def _get_confidence_text(self, score: float) -> str:
        """Get text description of confidence score"""
        if score >= 0.8:
            return "High"
        elif score >= 0.6:
            return "Medium"
        else:
            return "Low"
