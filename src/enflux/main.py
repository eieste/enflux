from enflux.core.cli.base import BaseCommand



class Command(BaseCommand):

    def add_arguments(self, parser):
        parser.add_argument("-v", "--verbose", action="store_true", help="Increase Verbosity")
    
    def handle(self, options):
        pass

if __name__ == "__main__":
    cmd = Command()
    cmd.run()