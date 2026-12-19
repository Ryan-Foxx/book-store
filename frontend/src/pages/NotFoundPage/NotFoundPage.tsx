import { Link } from "react-router-dom";
import {
    HiOutlineExclamationTriangle,
    HiOutlineHome,
    HiOutlineBookOpen,
    HiOutlineShoppingBag,
    HiOutlineSparkles,
} from "react-icons/hi2";

function NotFoundPage() {
    return (
        <>
            <div className="font-DanaRegular relative flex min-h-screen w-full items-center justify-center overflow-hidden bg-slate-50 p-4 text-slate-800 selection:bg-amber-500/20 selection:text-amber-700 sm:p-6">
                {/* ------------------------------------------------------------------ */}
                {/* Light Glassmorphic Background Gradient Blobs */}
                {/* ------------------------------------------------------------------ */}
                <div className="pointer-events-none absolute -top-32 -left-32 h-96 w-96 animate-pulse rounded-full bg-amber-400/20 blur-[100px]" />
                <div className="pointer-events-none absolute -right-32 -bottom-32 h-96 w-96 animate-pulse rounded-full bg-orange-500/15 blur-[100px] [animation-duration:4s]" />
                <div className="pointer-events-none absolute top-1/2 left-1/2 h-125 w-125 -translate-x-1/2 -translate-y-1/2 rounded-full bg-sky-400/10 blur-[130px]" />

                {/* ------------------------------------------------------------------ */}
                {/* Floating Animated Icons around the central card */}
                {/* ------------------------------------------------------------------ */}
                <div className="pointer-events-none absolute inset-0 overflow-hidden">
                    {/* Book Icon */}
                    <div className="absolute top-[18%] left-[16%] animate-bounce text-amber-500/50 [animation-duration:6s] sm:left-[22%]">
                        <HiOutlineBookOpen className="h-10 w-10 rotate-[-15deg] drop-shadow-[0_4px_12px_rgba(245,158,11,0.2)] sm:h-12 sm:w-12" />
                    </div>

                    {/* Shopping Bag Icon */}
                    <div className="absolute right-[16%] bottom-[22%] animate-bounce text-orange-500/50 [animation-delay:1s] [animation-duration:5s] sm:right-[22%]">
                        <HiOutlineShoppingBag className="h-10 w-10 rotate-12 drop-shadow-[0_4px_12px_rgba(249,115,22,0.2)] sm:h-14 sm:w-14" />
                    </div>

                    {/* Sparkle Icon */}
                    <div className="absolute top-[28%] right-[18%] animate-pulse text-indigo-500/40 [animation-duration:3s]">
                        <HiOutlineSparkles className="h-8 w-8 rotate-20 sm:h-10 sm:w-10" />
                    </div>

                    {/* Warning Icon */}
                    <div className="absolute bottom-[25%] left-[18%] animate-pulse text-rose-500/40 [animation-delay:2s] [animation-duration:4s]">
                        <HiOutlineExclamationTriangle className="h-8 w-8 rotate-[-10deg] sm:h-10 sm:w-10" />
                    </div>
                </div>

                {/* ------------------------------------------------------------------ */}
                {/* Central Glassmorphism Card */}
                {/* ------------------------------------------------------------------ */}
                <div className="relative z-10 mx-auto w-full max-w-lg rounded-3xl border border-slate-200/80 bg-white/70 p-8 text-center shadow-[0_20px_50px_rgba(0,0,0,0.07)] backdrop-blur-xl transition-all duration-500 hover:border-slate-300 hover:shadow-[0_25px_60px_rgba(0,0,0,0.12)] sm:p-12">
                    {/* 404 Large Gradient Number */}
                    <div className="relative mb-2 inline-block">
                        <span className="bg-linear-to-br from-amber-500 via-orange-500 to-rose-600 bg-clip-text text-7xl font-black tracking-wider text-transparent drop-shadow-sm sm:text-9xl">
                            404
                        </span>
                    </div>

                    {/* Error Title */}
                    <h1 className="mb-3 text-2xl font-bold tracking-wide text-slate-900 sm:text-3xl">
                        صفحه‌ای که دنبالش بودید پیدا نشد!
                    </h1>

                    {/* Error Description */}
                    <p className="font-DanaMedium mx-auto mb-8 max-w-md text-sm leading-relaxed text-slate-600 sm:text-base">
                        به نظر می‌رسد آدرس را اشتباه وارد کرده‌اید یا این صفحه
                        جابه‌جا شده است. بیایید به صفحه اصلی برگردیم.
                    </p>

                    {/* Navigation Action Button */}
                    <div className="flex flex-col items-center justify-center gap-4 sm:flex-row">
                        <Link
                            to="/"
                            className="group relative inline-flex w-full items-center justify-center gap-3 overflow-hidden rounded-2xl bg-linear-to-r from-amber-500 to-orange-600 px-8 py-4 text-sm font-bold text-white shadow-lg shadow-amber-500/25 transition-all duration-300 hover:scale-[1.02] hover:shadow-amber-500/40 active:scale-[0.98] sm:w-auto sm:text-base"
                        >
                            {/* Shimmer Effect on Hover */}
                            <div className="absolute inset-0 h-full w-1/2 -translate-x-full skew-x-[-20deg] bg-white/25 transition-transform duration-1000 group-hover:translate-x-[300%]" />

                            <HiOutlineHome className="h-5 w-5 text-white transition-transform group-hover:-translate-y-0.5" />
                            <span>بازگشت به صفحه اصلی</span>
                        </Link>
                    </div>

                    {/* Card Footer Brand text */}
                    <div className="font-DanaMedium mt-8 flex items-center justify-center border-t border-slate-200/60 pt-6 text-xs text-slate-400">
                        <span>کتابخانه آنلاین</span>
                    </div>
                </div>
            </div>
        </>
    );
}

export default NotFoundPage;
