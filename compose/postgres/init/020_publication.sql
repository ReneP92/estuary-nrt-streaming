-- Publication used by the Estuary Postgres CDC capture.

\connect market

DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_publication WHERE pubname = 'flow_publication') THEN
    CREATE PUBLICATION flow_publication FOR TABLE
      public.venues,
      public.instruments,
      public.prices,
      public.portfolios,
      public.trades;
  END IF;
END
$$;

GRANT SELECT ON public.venues, public.instruments, public.prices, public.portfolios, public.trades TO repl;
