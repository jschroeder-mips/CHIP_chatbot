# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python-based AI prompting and chip design performance analysis project that integrates with Google's Generative AI APIs. The project focuses on creating specialized AI personas for chip design engineering and performance analysis, particularly for RISC-V and MIPS architectures.

## Architecture and Components

### Core Application
- **app.py**: Main Python application entry point for the chatbot
- **system_prompt.md**: Comprehensive system prompt defining a chip design performance analyst persona with deep expertise in RISC-V/MIPS architectures, EDA tools, and performance optimization

### Configuration and Documentation
- **env-example**: Environment variables template for API configuration
- **google_genai_docs.txt**: Complete reference documentation for Google GenAI Python SDK, including client setup, model operations, and API usage patterns
- **README.md**: Project documentation (currently minimal)

## Key Technical Focus Areas

### Chip Design Specializations
- RISC-V (RV32I/RV64I, standard extensions M/A/F/D/C/V)
- MIPS (MIPS32/MIPS64 architectures)
- Custom instruction development and processor optimization
- EDA workflows (Synopsys, Cadence, Siemens tools)

### Performance Analysis Capabilities
- Hardware counter analysis and PMU programming
- IPC optimization targeting >1.5 for compute workloads
- Cache hierarchy optimization (L1 >95%, L2 >90%, LLC >80% hit rates)
- Memory bandwidth utilization >80% of theoretical limits
- Power efficiency and thermal management (<85°C junction temps)

## Environment Setup

### Required Environment Variables
Set up API access using one of these configurations:

**For Gemini Developer API:**
```bash
export GOOGLE_API_KEY='your-api-key'
export GEMINI_MODEL='gemini-2.5-flash'
```

Reference the `env-example` file for the template.

## Development Guidelines

### Python Dependencies
The project uses Google GenAI SDK. Install with:
```bash
pip install google-genai
```

For async performance improvements:
```bash
pip install google-genai[aiohttp]
```

### API Usage Patterns
The project leverages Google GenAI for:
- Content generation with specialized chip design context
- Function calling for performance analysis tools
- Streaming responses for real-time analysis feedback
- Structured JSON responses for performance metrics
- Multi-modal inputs (text, images, files)

## Common Development Tasks

Since this is a specialized AI prompting project, development typically involves:
- Refining the system prompt for better chip design analysis
- Integrating with performance profiling tools (VTune, μProf, Perf)
- Processing hardware counter data and performance metrics
- Generating performance reports and optimization recommendations

## Code Style and Conventions

- Follow Python best practices for any code development
- Maintain the structured format in system_prompt.md for consistency
- Keep environment configuration separate and secure
- Document any new performance analysis methodologies added to the system prompt

## Integration Points

The project is designed to work with:
- Hardware performance monitoring tools
- EDA design workflows
- Statistical analysis frameworks (Python/matplotlib, R)
- Simulation environments (Gem5, Verilator)
- Industry-standard profiling tools for RISC-V and MIPS architectures