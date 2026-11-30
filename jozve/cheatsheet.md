# روی اول: مبانی احتمال، متغیر تصادفی و توزیع‌ها

| گسسته | $P(X=k)$ | مقادیر | $\E X$ | $\Var X$ | $M_X(t)$ | نکته |
|---|---|---|---|---|---|---|
| برنولی $(p)$ | $p^k q^{1-k}$ | $\{0,1\}$ | $p$ | $pq$ | $q+pe^t$ | $q=1-p$ |
| دوجمله‌ای $(n,p)$ | $\binom nkp^kq^{n-k}$ | $0..n$ | $np$ | $npq$ | $(q+pe^t)^n$ | جمع $n$ برنولی مستقل |
| هندسی $(p)$ | $q^{k-1}p$ | $1,2,\ldots$ | $\frac1p$ | $\frac{q}{p^2}$ | $\frac{pe^t}{1-qe^t}$ | پرتاب تا اولین موفقیت؛ $\Prob(X>k)=q^k$، بی‌حافظه |
| دوجمله‌ای منفی $(r,p)$ | $\binom{k+r-1}{k}p^rq^k$ | $0,1,\ldots$ | $\frac{rq}p$ | $\frac{rq}{p^2}$ | $\big(\frac{p}{1-qe^t}\big)^r$ | $k$ شکست تا $r$امین موفقیت؛ تعداد کل پرتاب‌ها $n$: $\binom{n-1}{r-1}p^rq^{n-r}$ |
| پواسون $(\lambda)$ | $e^{-\lambda}\frac{\lambda^k}{k!}$ | $0,1,\ldots$ | $\lambda$ | $\lambda$ | $e^{\lambda(e^t-1)}$ | حد دوجمله‌ای با $np=\lambda$ |
| یکنواخت گسسته | $\frac1n$ | $1..n$ | $\frac{n+1}2$ | $\frac{n^2-1}{12}$ | $\frac1n\sum_ke^{tk}$ | |
| چندجمله‌ای | $\frac{n!}{k_1!\cdots k_r!}p_1^{k_1}\cdots p_r^{k_r}$ | $\sum k_i=n$ | $np_i$ | $np_i(1-p_i)$ | | $\Cov(K_i,K_j)=-np_ip_j$ |

| پیوسته | $f_X(x)$ | تکیه‌گاه | $\E X$ | $\Var X$ | $M_X(t)$ | نکته |
|---|---|---|---|---|---|---|
| یکنواخت $(a,b)$ | $\frac1{b-a}$ | $[a,b]$ | $\frac{a+b}2$ | $\frac{(b-a)^2}{12}$ | $\frac{e^{tb}-e^{ta}}{t(b-a)}$ | $F=\frac{x-a}{b-a}$ |
| نمایی $(\lambda)$ | $\lambda e^{-\lambda x}$ | $x\ge0$ | $\frac1\lambda$ | $\frac1{\lambda^2}$ | $\frac{\lambda}{\lambda-t}$ | $F=1-e^{-\lambda x}$، بی‌حافظه، $\E X^n=\frac{n!}{\lambda^n}$ |
| گاوسی $(\mu,\sigma^2)$ | $\frac{1}{\sqrt{2\pi}\sigma}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\R$ | $\mu$ | $\sigma^2$ | $e^{\mu t+\frac{\sigma^2t^2}{2}}$ | چولگی ۰، کشیدگی ۳ |
| لاپلاس $(\mu,b)$ | $\frac1{2b}e^{-\lvert x-\mu\rvert/b}$ | $\R$ | $\mu$ | $2b^2$ | $\frac{e^{\mu t}}{1-b^2t^2}$ | |
| ارلانگ/گاما $(k,\lambda)$ | $\frac{\lambda^kx^{k-1}e^{-\lambda x}}{(k-1)!}$ | $x\ge0$ | $\frac k\lambda$ | $\frac k{\lambda^2}$ | $\big(\frac{\lambda}{\lambda-t}\big)^k$ | جمع $k$ نمایی مستقل $(\lambda)$ |
| بتا $(\alpha,\beta)$ | $\frac{x^{\alpha-1}(1-x)^{\beta-1}}{B(\alpha,\beta)}$ | $[0,1]$ | $\frac{\alpha}{\alpha+\beta}$ | $\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$ | | $\mathrm{Beta}(1,1)=\mathcal U(0,1)$ |
| رایلی $(\sigma)$ | $\frac{x}{\sigma^2}e^{-\frac{x^2}{2\sigma^2}}$ | $x\ge0$ | $\sigma\sqrt{\frac\pi2}$ | $\frac{4-\pi}{2}\sigma^2$ | | $F=1-e^{-x^2/(2\sigma^2)}$ |
| کای‌دو $(k)$ | $\frac{x^{k/2-1}e^{-x/2}}{2^{k/2}\Gamma(k/2)}$ | $x\ge0$ | $k$ | $2k$ | $(1-2t)^{-\frac k2}$ | $\chi^2(2)=\mathrm{Exp}(\frac12)$ |
| لاگ‌نرمال | $\frac{1}{x\sigma\sqrt{2\pi}}e^{-\frac{(\ln x-\mu)^2}{2\sigma^2}}$ | $x>0$ | $e^{\mu+\frac{\sigma^2}2}$ | $(e^{\sigma^2}-1)e^{2\mu+\sigma^2}$ | | $\ln X\sim\mathcal N(\mu,\sigma^2)$ |
| کوشی $(x_0,\gamma)$ | $\frac{1}{\pi\gamma[1+(\frac{x-x_0}{\gamma})^2]}$ | $\R$ | ندارد | ندارد | ندارد | $F=\frac12+\frac1\pi\arctan\frac{x-x_0}{\gamma}$ |

## مجموعه‌ها و شمارش

دمورگان: $(\bigcup A_i)^c=\bigcap A_i^c$ و $(\bigcap A_i)^c=\bigcup A_i^c$؛ $A\setminus B=A\cap B^c$.

اصل ضرب: $|A_1\times\cdots\times A_k|=\prod|A_i|$. جایگشت $n!$؛ انتخاب **مرتب** $k$ از $n$: $\frac{n!}{(n-k)!}$؛ با تکرار $n^k$؛ نامرتب $\binom nk$.

$\binom nk=\binom n{n-k}=\binom{n-1}{k-1}+\binom{n-1}k$؛ $\sum_k\binom nk=2^n$؛ چندجمله‌ای $\frac{n!}{k_1!\cdots k_r!}$.

ستاره و میله: جواب‌های $x_1+\cdots+x_k=n$ با $x_i\ge0$: $\binom{n+k-1}{k-1}$؛ با $x_i\ge1$: $\binom{n-1}{k-1}$.

$|A\cup B|=|A|+|B|-|A\cap B|$. استرلینگ: $n!\approx\sqrt{2\pi n}(\frac ne)^n$؛ $\binom nr\le(\frac{ne}r)^r$.

## اصول کولموگروف و نتایج

$(\Omega,\F,\Prob)$: (۱) $\Prob(A)\ge0$ (۲) $\Prob(\Omega)=1$ (۳) جمع‌پذیری شمارا برای رویدادهای **ناسازگار**.

$\Prob(\varnothing)=0$، $\Prob(A^c)=1-\Prob(A)$، $A\subseteq B\Rightarrow\Prob(A)\le\Prob(B)$ و $\Prob(B\setminus A)=\Prob(B)-\Prob(A)$.

$\Prob(A\cup B)=\Prob(A)+\Prob(B)-\Prob(AB)$؛ سه‌تایی: $\sum\Prob(A_i)-\sum\Prob(A_iA_j)+\Prob(A_1A_2A_3)$.

شمول و عدم شمول: $\Prob(\bigcup_{i=1}^nA_i)=\sum_{\varnothing\ne S\subseteq[n]}(-1)^{|S|+1}\Prob(\bigcap_{i\in S}A_i)$. «دقیقاً یکی از $A,B$»: $\Prob(A)+\Prob(B)-2\Prob(AB)$.

کران اجتماع: $\Prob(\bigcup A_i)\le\sum\Prob(A_i)$ و $\Prob(\bigcap A_i)\ge1-\sum\Prob(A_i^c)$؛ مثلاً $\Prob(AB)\ge\Prob(A)+\Prob(B)-1$.

میدان سیگما $\F$: شامل $\Omega$، بسته تحت متمم و اجتماع شمارا. برای $\R$: بورل، که از بازه‌ها ساخته می‌شود؛ پس CDF توزیع را کامل تعیین می‌کند.

هم‌احتمال: $\Prob(A)=\frac{|A|}{|\Omega|}$. **ترفند:** برای «حداقل یکی» از متمم: $1-\Prob(\text{هیچ})$.

## احتمال شرطی و قانون بیز

$\Prob(A\given B)=\frac{\Prob(AB)}{\Prob(B)}$؛ $\Prob(\cdot\given B)$ خودش اندازه احتمال است: $\Prob(A^c\given B)=1-\Prob(A\given B)$.

زنجیره‌ای: $\Prob(A_1\cdots A_n)=\prod_{i=1}^n\Prob(A_i\given A_1\cdots A_{i-1})$؛ برای نمونه‌گیری بدون جایگذاری عالی است.

احتمال کل ($A_i$ افراز $\Omega$): $\Prob(E)=\sum_i\Prob(E\given A_i)\Prob(A_i)$.

بیز: $\Prob(A_j\given E)=\frac{\Prob(E\given A_j)\Prob(A_j)}{\sum_i\Prob(E\given A_i)\Prob(A_i)}$؛ یعنی $\text{پسین}\propto\text{درست‌نمایی}\times\text{پیشین}$.

**دام:** $\Prob(A\given B)\neq\Prob(B\given A)$. آزمایش مثبت برای بیماری نادر: پیشین کوچک، پسین هم کوچک می‌ماند. مونتی هال: با عوض کردن در، برد $\frac23$.

دو فرزند: $\Prob(\text{دو پسر}\given\text{دست‌کم یک پسر})=\frac13$ ولی $\Prob(\text{دو پسر}\given\text{اولی پسر})=\frac12$.

بیز با دو آزمایش مستقل به شرط وضعیت: درست‌نمایی‌ها ضرب می‌شوند؛ پسین اول، پیشین دوم است.

## استقلال

مستقل: $\Prob(AB)=\Prob(A)\Prob(B)$، یعنی $\Prob(A\given B)=\Prob(A)$؛ آنگاه $(A^c,B)$ و $(A^c,B^c)$ هم مستقل‌اند.

$n$ رویداد: برای **هر** زیرمجموعه $S$: $\Prob(\bigcap_SA_i)=\prod_S\Prob(A_i)$. $\text{دوبه‌دو}\not\Rightarrow\text{متقابل}$ (دو سکه: شیرِ اول، شیرِ دوم، «یکسان»).

ناسازگار با احتمال مثبت یعنی **وابسته**. استقلال شرطی $\Prob(AB\given C)=\Prob(A\given C)\Prob(B\given C)$ و استقلال، هیچ‌کدام دیگری را نتیجه نمی‌دهد.

برنولی تکراری: $\Prob(k\ \text{موفقیت از}\ n)=\binom nkp^kq^{n-k}$؛ دست‌کم یک موفقیت: $1-q^n$.

روز تولد: $\Prob(\text{بی‌تکرار})=\prod_{i=0}^{n-1}(1-\frac i{365})\approx e^{-n(n-1)/730}$؛ برای $n=23$ احتمال هم‌تولدی $0.507$.

## گراف تصادفی $G(n,p)$

هر یال مستقلاً با احتمال $p$: تعداد یال‌ها $\sim\mathrm{Bin}(\binom n2,p)$ و $\E[\#\text{مثلث}]=\binom n3p^3$.

مثلث در گراف ۴رأسی (شمول و عدم شمول): $4p^3-6p^5+3p^6$.

کلیک $r$تایی: $\Prob(\exists)\le\binom nrp^{\binom r2}\le(\frac{ne}{r}p^{\frac{r-1}2})^r$.

## متغیر تصادفی، CDF و PDF

$X:\Omega\to\R$ با $\{X\le x\}$ رویداد. PMF: $P_X(x)=\Prob(X=x)$، $\sum_xP_X(x)=1$.

CDF $F(x)=\Prob(X\le x)$: نانزولی، از راست پیوسته، $F(-\infty)=0$، $F(\infty)=1$.

$\Prob(a<X\le b)=F(b)-F(a)$؛ $\Prob(X=x)=F(x)-F(x^-)$؛ $\Prob(X<x)=F(x^-)$؛ $\Prob(X>x)=1-F(x)$.

PDF: $f=F'\ge0$، $\int f=1$، $\Prob(a\le X\le b)=\int_a^bf$. $f$ می‌تواند از ۱ بزرگ‌تر باشد؛ در حالت پیوسته $\Prob(X=x)=0$ و $\Prob(x<X\le x+\Delta)\approx f(x)\Delta$.

مخلوط: $f=\sum_kp_k\delta(x-x_k)+f_c(x)$؛ غربال $\int g(x)\delta(x-a)\dd x=g(a)$؛ $\frac{\dd}{\dd x}\ind(x\ge a)=\delta(x-a)$. (دماسنج نامطمئن: $p\,\mathcal N(\mu,\sigma^2)+(1-p)\delta(x-\mu')$.)

تساوی a.s.: $\Prob(X\neq Y)=0$؛ هم‌توزیع: $F_X=F_Y$ (ضعیف‌تر). [i.i.d.]{.en}: مستقل و هم‌توزیع.

استقلال دو متغیر: $F_{XY}=F_XF_Y$ معادل $f_{XY}=f_Xf_Y$؛ آنگاه $g(X)$ و $h(Y)$ هم مستقل‌اند.

## گاوسی

$Z=\frac{X-\mu}{\sigma}\sim\mathcal N(0,1)$؛ $\Prob(a<X\le b)=\Phi(\frac{b-\mu}\sigma)-\Phi(\frac{a-\mu}\sigma)$؛ $\Phi(-z)=1-\Phi(z)$؛ $\Prob(|Z|\le z)=2\Phi(z)-1$.

قاعده ۶۸–۹۵–۹۹٫۷ برای فاصله $\sigma$، $2\sigma$ و $3\sigma$. $aX+b\sim\mathcal N(a\mu+b,a^2\sigma^2)$؛ $\phi'(z)=-z\phi(z)$.

$F_X(x)=\frac12+\frac12\mathrm{erf}(\frac{x-\mu}{\sqrt2\sigma})$ با $\mathrm{erf}(z)=\frac2{\sqrt\pi}\int_0^ze^{-t^2}\dd t$. جدول $\Phi$ در روی دوم.

## توزیع شرطی، بی‌حافظگی، مخلوط

$F(x\given B)=\frac{\Prob(X\le x,B)}{\Prob(B)}$؛ $f(x\given X\in A)=\frac{f(x)}{\Prob(X\in A)}$ روی $A$ و صفر بیرون آن.

بی‌حافظگی: $\Prob(X>s+t\given X>s)=\Prob(X>t)$؛ تنها نمایی (پیوسته) و هندسی (گسسته). نمایی: $f(x\given X>a)=\lambda e^{-\lambda(x-a)}$ برای $x>a$، پس $\E[X\given X>a]=a+\frac1\lambda$.

میانگین شرطی به یک رویداد: $\E[X\given A]=\frac{\E[X\ind_A]}{\Prob(A)}$ و $\E X=\sum_i\E[X\given A_i]\Prob(A_i)$ (افراز).

مخلوط: $f=\sum_ip_if_i$؛ $\E X=\sum_ip_i\mu_i$؛ $\Var X=\sum_ip_i(\sigma_i^2+\mu_i^2)-(\sum_ip_i\mu_i)^2$. نمونه‌برداری: اول مؤلفه، بعد نمونه.

تقریب پواسون: $n\to\infty$، $p\to0$، $np=\lambda$: $\binom nkp^kq^{n-k}\to e^{-\lambda}\frac{\lambda^k}{k!}$.

فرایند پواسون با نرخ $\lambda$: تعداد در زمان $t$ پواسون $(\lambda t)$، فاصله رخدادها نمایی $(\lambda)$، زمان رخداد $k$ام ارلانگ $(k,\lambda)$.

# روی دوم: میانگین، چند متغیر و قضیه حد مرکزی

| $z$ | $0$ | $0.25$ | $0.5$ | $0.75$ | $1$ | $1.25$ | $1.28$ | $1.5$ | $1.645$ | $1.75$ | $1.96$ | $2$ | $2.33$ | $2.5$ | $2.576$ | $3$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\Phi(z)$ | $.5$ | $.5987$ | $.6915$ | $.7734$ | $.8413$ | $.8944$ | $.8997$ | $.9332$ | $.95$ | $.9599$ | $.975$ | $.9772$ | $.9901$ | $.9938$ | $.995$ | $.9987$ |

## میانگین

$\E X=\sum_xxP(x)=\int xf(x)\dd x$ (اگر $\E|X|<\infty$). $\E g(X)=\int g(x)f(x)\dd x$ بدون نیاز به $f_{g(X)}$.

خطی همیشه: $\E[aX+bY+c]=a\E X+b\E Y+c$. مستقل: $\E[XY]=\E X\E Y$ و $\E[g(X)h(Y)]=\E g\,\E h$.

نشانگر: $\E\ind_A=\Prob(A)$؛ شمارش = جمع نشانگرها، پس $\E[\#]=\sum_i\Prob(A_i)$ (حتی با وابستگی).

دم: برای $X\ge0$: $\E X=\int_0^\infty\Prob(X>x)\dd x$؛ صحیح نامنفی: $\E X=\sum_{k\ge1}\Prob(X\ge k)$.

اگر توزیع حول $c$ متقارن باشد، $\E X=c$ (اگر وجود داشته باشد). کوشی میانگین ندارد ($\int|x|f=\infty$).

ینسن ($g$ محدب): $g(\E X)\le\E g(X)$؛ $(\E X)^2\le\E X^2$؛ برای $X>0$: $\E\frac1X\ge\frac1{\E X}$ و $\E\ln X\le\ln\E X$.

قانون اعداد بزرگ: $\bar X_n\to\mu$؛ $\Prob(|\bar X_n-\mu|\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}$.

## واریانس، مد و میانه

$\Var X=\E(X-\mu)^2=\E X^2-\mu^2\ge0$؛ $\Var(aX+b)=a^2\Var X$؛ $\Var X=0$ یعنی $X$ ثابت (a.s.).

مستقل: $\Var(\sum X_i)=\sum\Var X_i$؛ [i.i.d.]{.en}: $\Var\bar X_n=\frac{\sigma^2}n$. گسسته: $\Var X=\E[X(X-1)]+\E X-(\E X)^2$ (دوجمله‌ای: $\E[X(X-1)]=n(n-1)p^2$؛ پواسون: $\lambda^2$).

تاس سالم: $\E=3.5$، $\Var=\frac{35}{12}$. نشانگرها: $\Var\ind_A=\Prob(A)(1-\Prob(A))$ و $\Cov(\ind_A,\ind_B)=\Prob(AB)-\Prob(A)\Prob(B)$.

مد: $\argmax f$. میانه: $F(m)=\frac12$. $\E(X-c)^2$ در $c=\E X$ و $\E|X-c|$ در $c=\text{میانه}$ کمینه است. چولگی به راست: $\text{مد}<\text{میانه}<\text{میانگین}$.

## گشتاورها، MGF و تابع مشخصه

$m_n=\E X^n$، $\mu_n=\E(X-\mu)^n$؛ چولگی $\frac{\mu_3}{\sigma^3}$، کشیدگی $\frac{\mu_4}{\sigma^4}$. گاوسی: $\E Z^{2k}=(2k-1)!!$، فردها صفر، $\E Z^4=3$.

$M(t)=\E e^{tX}$: $M(0)=1$، $M^{(n)}(0)=\E X^n$، $M_{aX+b}(t)=e^{bt}M(at)$، مستقل: $M_{X+Y}=M_XM_Y$. یکتایی (اگر حول ۰ متناهی).

مشخصه $\Phi_X(\omega)=\E e^{j\omega X}=M(j\omega)$: همیشه وجود دارد، $|\Phi|\le\Phi(0)=1$، $\Phi^{(n)}(0)=j^nm_n$، برای جمع مستقل‌ها ضرب می‌شود، یکتا. گاوسی $e^{j\mu\omega-\sigma^2\omega^2/2}$؛ نمایی $(1-\frac{j\omega}\lambda)^{-1}$؛ کوشی $e^{jx_0\omega-\gamma|\omega|}$؛ برنولی $pe^{j\omega}+q$.

## تابع یک متغیر: $Y=g(X)$

روش کلی: $F_Y(y)=\Prob(g(X)\le y)$ و بعد مشتق. گسسته: $P_Y(y)=\sum_{x:g(x)=y}P_X(x)$.

یک‌به‌یک: $f_Y(y)=f_X(g^{-1}(y))\,|\frac{\dd g^{-1}}{\dd y}|$؛ خطی: $f_{aX+b}(y)=\frac1{|a|}f_X(\frac{y-b}a)$.

کلی (ریشه‌های $g(x_k)=y$): $f_Y(y)=\sum_k\frac{f_X(x_k)}{|g'(x_k)|}$. مثلاً $f_{X^2}(y)=\frac{f(\sqrt y)+f(-\sqrt y)}{2\sqrt y}$؛ $Z^2\sim\chi^2(1)$.

لایب‌نیتس: $\frac{\dd}{\dd y}\int_{a(y)}^{b(y)}f=f(b)b'-f(a)a'$.

$F_X(X)\sim\mathcal U(0,1)$ و $F^{-1}(U)\sim F$؛ مثلاً $-\frac1\lambda\ln(1-U)\sim\mathrm{Exp}(\lambda)$. در حالت کلی $\E g(X)\neq g(\E X)$.

## توزیع مشترک

$F_{XY}(x,y)=\Prob(X\le x,Y\le y)$؛ $F_X(x)=F_{XY}(x,\infty)$؛ مستطیل: $F(x_2,y_2)-F(x_1,y_2)-F(x_2,y_1)+F(x_1,y_1)$.

$f_{XY}=\frac{\partial^2F}{\partial x\partial y}$؛ $\Prob((X,Y)\in S)=\iint_Sf_{XY}$؛ حاشیه: $f_X=\int f_{XY}\dd y$ (جدول گسسته: جمع سطر یا ستون).

استقلال یعنی $f_{XY}=g(x)h(y)$ روی تکیه‌گاه **مستطیلی**. تکیه‌گاه غیرمستطیلی (مثل $0<y<x<1$) یعنی **وابسته**.

تکین: جرم روی یک خط (مثلاً $Y=aX+b$) یا نقطه‌ها؛ چگالی مشترک معمولی ندارد (با CDF یا دلتا کار کنید).

**انتگرال دوگانه:** ناحیه را رسم کنید؛ حدود درونی تابع متغیر بیرونی، حدود بیرونی عدد. قطبی: $\dd x\dd y=r\dd r\dd\theta$.

## چگالی شرطی و میانگین شرطی

گسسته: $\Prob(Y=y\given X=x)=\frac{P_{XY}(x,y)}{P_X(x)}$؛ پیوسته: $f_{Y|X}(y\given x)=\frac{f_{XY}(x,y)}{f_X(x)}$؛ $f_{XY}=f_Xf_{Y|X}$؛ بیز: $f_{X|Y}=\frac{f_{Y|X}f_X}{\int f_{Y|X}f_X\dd x}$.

احتمال کل پیوسته: $f_Y(y)=\int f_{Y|X}(y\given x)f_X(x)\dd x$؛ $\Prob(A)=\int\Prob(A\given X=x)f_X(x)\dd x$.

$\E[Y\given X=x]=\int yf_{Y|X}\dd y$؛ $\E[Y\given X]$ متغیری تصادفی (تابع $X$) است.

میانگین کل: $\E[\E[Y\given X]]=\E Y$؛ $\E[g(X)Y\given X]=g(X)\E[Y\given X]$؛ مستقل: $\E[Y\given X]=\E Y$.

واریانس کل: $\Var Y=\E[\Var(Y\given X)]+\Var(\E[Y\given X])$.

## مشترکاً گاوسی

$f_{XY}=\frac{1}{2\pi\sigma_1\sigma_2\sqrt{1-r^2}}\exp\Big[\frac{-Q}{2(1-r^2)}\Big]$ با $Q=u^2-2ruv+v^2$، $u=\frac{x-\mu_1}{\sigma_1}$، $v=\frac{y-\mu_2}{\sigma_2}$.

حاشیه‌ها گاوسی؛ $r=0$ یعنی **استقلال**؛ $\Var(aX+bY)=a^2\sigma_1^2+b^2\sigma_2^2+2abr\sigma_1\sigma_2$؛ هر $aX+bY$ گاوسی؛ $X\given Y=y\sim\mathcal N\big(\mu_1+r\frac{\sigma_1}{\sigma_2}(y-\mu_2),(1-r^2)\sigma_1^2\big)$. $\text{حاشیه گاوسی}\not\Rightarrow\text{مشترکاً گاوسی}$.

## کوواریانس و همبستگی

$\Cov=\E[XY]-\E X\E Y$؛ $\Cov(X,X)=\Var X$؛ $\Cov(aX+b,cY+d)=ac\Cov(X,Y)$؛ دوخطی: $\Cov(\sum a_iX_i,\sum b_jY_j)=\sum\sum a_ib_j\Cov(X_i,Y_j)$.

$\rho=\frac{\Cov}{\sigma_X\sigma_Y}$، $|\rho|\le1$ (کوشی–شوارتز $(\E XY)^2\le\E X^2\E Y^2$)؛ $|\rho|=1$ یعنی $Y=aX+b$.

$\Var(X\pm Y)=\Var X+\Var Y\pm2\Cov$؛ $\Var(\sum a_iX_i)=\sum_i\sum_ja_ia_j\Cov(X_i,X_j)$.

$\text{مستقل}\Rightarrow\text{ناهمبسته}$، ولی نه برعکس ($X\sim\mathcal U(-1,1)$، $Y=X^2$). متعامد: $\E[XY]=0$.

## تابع دو متغیر و جمع

$F_Z(z)=\iint_{g(x,y)\le z}f_{XY}$. جمع: $f_{X+Y}(z)=\int f_{XY}(x,z-x)\dd x$ و برای مستقل‌ها کانولوشن $\int f_X(x)f_Y(z-x)\dd x$ (**حدود را از تکیه‌گاه بگیرید**). گسسته: $\sum_k\Prob(X=k)\Prob(Y=z-k)$.

نسبت: $f_{X/Y}(z)=\int|y|f_{XY}(zy,y)\dd y$؛ ضرب: $f_{XY}(z)=\int\frac1{|x|}f_{XY}(x,\frac zx)\dd x$.

جمع‌های مستقل: $\mathcal N+\mathcal N$ گاوسی (میانگین‌ها و واریانس‌ها جمع)؛ $\mathrm{Pois}(\lambda_1)+\mathrm{Pois}(\lambda_2)=\mathrm{Pois}(\lambda_1+\lambda_2)$؛ $\mathrm{Bin}(n,p)+\mathrm{Bin}(m,p)=\mathrm{Bin}(n+m,p)$؛ $k$ نمایی $(\lambda)$: ارلانگ؛ $\mathcal U+\mathcal U$: مثلثی؛ دو تاس: $\frac{6-|z-7|}{36}$.

نمایی‌ها: $\min(\mathrm{Exp}(\lambda),\mathrm{Exp}(\mu))\sim\mathrm{Exp}(\lambda+\mu)$ و $\Prob(X<Y)=\frac{\lambda}{\lambda+\mu}$.

$Z_i$ i.i.d. $\mathcal N(0,1)$: $\sum_{i=1}^kZ_i^2\sim\chi^2(k)$. $X,Y$ i.i.d. $\mathcal N(0,\sigma^2)$: $\sqrt{X^2+Y^2}\sim\text{رایلی}(\sigma)$، $\frac XY\sim\text{کوشی}(0,1)$، زاویه یکنواخت.

## آماره‌های ترتیبی

$F_{\max}=F^n$، $f_{\max}=nfF^{n-1}$؛ $F_{\min}=1-(1-F)^n$، $f_{\min}=nf(1-F)^{n-1}$.

$k$امین کوچک‌ترین: $f_{(k)}=\frac{n!}{(k-1)!(n-k)!}F^{k-1}(1-F)^{n-k}f$ (یکی در $\dd x$، $k-1$ پایین، $n-k$ بالا). $\mathcal U(0,1)$: $X_{(k)}\sim\mathrm{Beta}(k,n-k+1)$، $\E X_{(k)}=\frac k{n+1}$. کمینه $n$ نمایی: $\mathrm{Exp}(n\lambda)$.

مشترک $(\min,\max)$ دو $\mathcal U(0,1)$: چگالی $2$ روی $0<y<x<1$.

## قضیه حد مرکزی

$X_i$ i.i.d. با $\mu$ و $\sigma^2<\infty$: $Z_n=\frac{\sum X_i-n\mu}{\sigma\sqrt n}\xrightarrow{d}\mathcal N(0,1)$؛ پس $\sum X_i\approx\mathcal N(n\mu,n\sigma^2)$ و $\bar X_n\approx\mathcal N(\mu,\frac{\sigma^2}n)$.

تصحیح پیوستگی (گسسته): $\Prob(S\le k)\approx\Phi(\frac{k+0.5-n\mu}{\sigma\sqrt n})$. مثال: ۴۰۰ پرتاب، $\Prob(S>220)\approx1-\Phi(2.05)=0.020$.

اثبات با MGF: $M(\frac t{\sqrt n})^n=(1+\frac{t^2}{2n}+o(\frac1n))^n\to e^{t^2/2}$.

## نتایج و الگوهای پرتکرار

$X,Y$ پیوسته i.i.d.: $\Prob(X<Y)=\frac12$ و $\Prob(X=Y)=0$. مجموع و تفاضل دو تاس: ناهمبسته ولی وابسته.

کلکسیونر $N$ کارت: $\E T=N\sum_{k=1}^N\frac1k\approx N\ln N$ (جمع هندسی‌ها با $p=\frac{N-k+1}N$).

پواسون‌های مستقل: $X\given X+Y=n\sim\mathrm{Bin}(n,\frac{\lambda_1}{\lambda_1+\lambda_2})$.

$f_{XY}=e^{-y}$ روی $0<x<y$: $X\sim\mathrm{Exp}(1)$، $Y\sim$ ارلانگ $(2,1)$، $X\given Y=y\sim\mathcal U(0,y)$، $\E[X\given Y]=\frac Y2$.

نقطه یکنواخت در دایره واحد: $f_X(x)=\frac2\pi\sqrt{1-x^2}$، $f_R(r)=2r$؛ $X,Y$ ناهمبسته ولی وابسته.

$U\sim\mathcal U(0,1)$: $-\ln U\sim\mathrm{Exp}(1)$؛ نمونه از $f(z)=2z$: $\sqrt U$. $\max$ از $n$ نمایی $(1)$: $\E=\sum_{k=1}^n\frac1k$.

سکه با $p\sim\mathcal U(0,1)$: $\Prob(\text{شیر اول})=\frac12$، $\Prob(\text{شیر دوم}\given\text{شیر اول})=\frac23$؛ پسین $\mathrm{Beta}(k+1,n-k+1)$، پیش‌بینی $\frac{k+1}{n+2}$.

$M_X(t)=\sum_kp_ke^{tx_k}$ یعنی $\Prob(X=x_k)=p_k$. $\E[(aX+b)^2]=a^2(\sigma^2+\mu^2)+2ab\mu+b^2$.

## اشتباه‌های رایج

$\E[g(X)]\neq g(\E X)$ مگر $g$ خطی؛ $\E[XY]=\E X\E Y$ فقط با ناهمبستگی (مثلاً استقلال).

$\Var(X-Y)=\Var X+\Var Y-2\Cov$ (نه تفاضل واریانس‌ها)؛ $\Var(aX)=a^2\Var X$.

در کانولوشن و انتگرال دوگانه، حدود را از **تکیه‌گاه** بگیرید و حالت‌ها (مثلاً $z<1$ و $z>1$) را جدا کنید.

چگالی تبدیل: ضریب $|\frac{\dd x}{\dd y}|$ و جمع روی **همه** ریشه‌ها را فراموش نکنید؛ تکیه‌گاه جدید را بنویسید.

ناسازگار ≠ مستقل؛ ناهمبسته ≠ مستقل؛ $\Prob(A\given B)\neq\Prob(B\given A)$. در گسسته $\Prob(X\le k)\neq\Prob(X<k)$.

## ابزار ریاضی

$\sum_{k\ge0}r^k=\frac1{1-r}$، $\sum_{k\ge1}kr^{k-1}=\frac1{(1-r)^2}$، $\sum_{k=0}^{n-1}r^k=\frac{1-r^n}{1-r}$، $\sum\frac{\lambda^k}{k!}=e^\lambda$، $\sum k=\frac{n(n+1)}2$، $\sum k^2=\frac{n(n+1)(2n+1)}6$.

$(1+\frac xn)^n\to e^x$؛ $1-x\le e^{-x}$؛ $\ln(1+x)\approx x-\frac{x^2}2$؛ $e^x=\sum\frac{x^k}{k!}$؛ $\lim x^ne^{-x}=0$.

مارکوف ($X\ge0$): $\Prob(X\ge a)\le\frac{\E X}a$؛ چبی‌شف: $\Prob(|X-\mu|\ge\varepsilon)\le\frac{\sigma^2}{\varepsilon^2}$.

$\int_0^\infty x^ne^{-\lambda x}\dd x=\frac{n!}{\lambda^{n+1}}$؛ $\int_0^\infty x^{a-1}e^{-\lambda x}\dd x=\frac{\Gamma(a)}{\lambda^a}$؛ $\Gamma(n)=(n-1)!$، $\Gamma(a+1)=a\Gamma(a)$، $\Gamma(\frac12)=\sqrt\pi$؛ $B(a,b)=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}$.

$\int_{\R}e^{-x^2/2}\dd x=\sqrt{2\pi}$؛ $\int_{\R}e^{-ax^2+bx}\dd x=\sqrt{\frac\pi a}e^{\frac{b^2}{4a}}$. جزءبه‌جزء: $\int u\dd v=uv-\int v\dd u$. فرد روی بازه متقارن: ۰. $\int\frac{\dd x}{1+x^2}=\arctan x$.

تغییر متغیر دوبعدی: $f_{UV}=f_{XY}\cdot|J|$ با $J=\det\frac{\partial(x,y)}{\partial(u,v)}$؛ قطبی $|J|=r$.
