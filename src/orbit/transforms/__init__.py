"""pandas transforms: raw/staging frames -> conformed staging/mart frames.

Each domain module exposes a ``transform_<domain>(df) -> df`` entry point plus
whatever domain-specific helpers it needs. Shared plumbing lives in
``transforms.common``.
"""
